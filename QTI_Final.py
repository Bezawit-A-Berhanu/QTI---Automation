import tkinter as tk
from tkinter import messagebox, filedialog, ttk
import re
from lxml import etree
import traceback

# --------- FORMAT PARSER --------- #
def parse_guided_format(text, q_sep, opt_regex, answer_prefix, explanation_prefix):
    try:
        question_blocks = re.split(q_sep, text.strip())
        questions = []
        for idx, block in enumerate(question_blocks, start=1):
            lines = block.strip().split('\n')
            if not lines:
                continue

            question_text = lines[0].strip().strip("*").strip()
            options, answer, explanation = [], None, None
            for line in lines[1:]:
                line = line.strip()
                if line.lower().startswith(answer_prefix.lower()):
                    answer = line[len(answer_prefix):].strip()
                elif line.lower().startswith(explanation_prefix.lower()):
                    explanation = line[len(explanation_prefix):].strip()
                elif re.match(opt_regex, line):
                    options.append(line)
                elif line.startswith("*"):  # For formats like "*c) Option"
                    options.append(line[1:].strip())
                    answer = line[1:].strip()

            if len(options) < 2:
                raise ValueError(f"Not enough options in question #{idx}: \"{question_text}\"")
            if not answer:
                raise ValueError(f"Missing answer in question #{idx}: \"{question_text}\"")
            if not explanation:
                raise ValueError(f"Missing explanation in question #{idx}: \"{question_text}\"")

            questions.append({
                'question': question_text,
                'options': options,
                'answer': answer,
                'explanation': explanation
            })
        return questions
    except Exception as e:
        raise ValueError(f"Guided format parsing failed: {e}")

# --------- QTI CREATOR --------- #
def create_qti(questions, output_path, points_per_question):
    qti = etree.Element("questestinterop")
    for i, q in enumerate(questions):
        item = etree.SubElement(qti, "item", ident=f"q{i+1}", title=f"Question {i+1}")
        presentation = etree.SubElement(item, "presentation")
        flow = etree.SubElement(presentation, "flow")
        material = etree.SubElement(flow, "material")
        mattext = etree.SubElement(material, "mattext")
        mattext.text = q['question']
        response_lid = etree.SubElement(flow, "response_lid", ident="response1", rcardinality="Single")
        render_choice = etree.SubElement(response_lid, "render_choice")

        for option_id, option in enumerate(q['options'], start=1):
            response_label = etree.SubElement(render_choice, "response_label", ident=f"option{option_id}")
            mat = etree.SubElement(response_label, "material")
            mattext = etree.SubElement(mat, "mattext")
            mattext.text = option

        resprocessing = etree.SubElement(item, "resprocessing")
        outcomes = etree.SubElement(resprocessing, "outcomes")
        etree.SubElement(outcomes, "decvar", varname="SCORE", vartype="Decimal", default=str(points_per_question))
        correct_resp = etree.SubElement(resprocessing, "respcondition", title="correct")
        conditionvar = etree.SubElement(correct_resp, "conditionvar")
        varequal = etree.SubElement(conditionvar, "varequal", respident="response1")
        try:
            correct_option_id = q['options'].index(q['answer']) + 1
            varequal.text = f"option{correct_option_id}"
        except:
            varequal.text = "option1"
        etree.SubElement(correct_resp, "setvar", action="Set").text = str(points_per_question)
        incorrect_resp = etree.SubElement(resprocessing, "respcondition", title="incorrect")
        etree.SubElement(incorrect_resp, "conditionvar")
        etree.SubElement(incorrect_resp, "setvar", action="Set").text = "0"

    tree = etree.ElementTree(qti)
    tree.write(output_path, pretty_print=True, xml_declaration=True, encoding='UTF-8')

# --------- GUI --------- #
def run_app():
    def convert():
        content = text_input.get("1.0", tk.END)
        error_label.config(text="")

        try:
            if not content.strip():
                raise ValueError("Please paste the question text.")

            points = point_entry.get().strip()
            if not points:
                raise ValueError("Please enter the point value per question.")
            try:
                points = float(points)
            except ValueError:
                raise ValueError("Points must be a numeric value.")

            question_start_key = question_start_var.get().split(" —")[0].strip()
            option_style_key = option_style_var.get().split(" —")[0].strip()

            q_sep = {'bold': r'(?=\*\*.+?\*\*)', 'question': r'(?=Question \d+:)', 'newline': r'\n\s*\n'}[question_start_key]
            opt_regex = {'A)': r'^[A-D]\)', 'a)': r'^[a-d]\)', '· A)': r'^·\s[A-D]\)', '1)': r'^\d+\)'}[option_style_key]
            answer_prefix = answer_prefix_entry.get()
            explanation_prefix = explanation_prefix_entry.get()

            questions = parse_guided_format(content, q_sep, opt_regex, answer_prefix, explanation_prefix)

            preview = "\n\n".join([
                f"Q{i+1}: {q['question']}\nOptions: {', '.join(q['options'])}\nAnswer: {q['answer']}\nExplanation: {q['explanation']}"
                for i, q in enumerate(questions)
            ])
            messagebox.showinfo("Parsed Questions Preview", preview)

            output_path = filedialog.asksaveasfilename(defaultextension=".xml", filetypes=[("XML files", "*.xml")])
            if output_path:
                create_qti(questions, output_path, points)
                messagebox.showinfo("Success", f"QTI file saved to {output_path}")
        except Exception as e:
            error_label.config(text=f"\u274C Error: {str(e)}")
            print(traceback.format_exc())

    root = tk.Tk()
    root.title("QTI Converter - FUSE")
    root.geometry("1000x700")

    main_frame = tk.Frame(root)
    main_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    # ---------- LEFT SIDE: Input Area ---------- #
    left_frame = tk.Frame(main_frame)
    left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

    tk.Label(left_frame, text="Points Per Question:", font=("Arial", 11)).pack(anchor="w")
    point_entry = tk.Entry(left_frame, font=("Arial", 11))
    point_entry.insert(0, "1")
    point_entry.pack(fill=tk.X, pady=5)

    tk.Label(left_frame, text="Paste your questions below:", font=("Arial", 12)).pack(anchor="w")
    text_frame = tk.Frame(left_frame)
    text_frame.pack(fill=tk.BOTH, expand=True)

    text_scroll = tk.Scrollbar(text_frame)
    text_input = tk.Text(text_frame, wrap=tk.WORD, font=("Arial", 11), yscrollcommand=text_scroll.set)
    text_scroll.config(command=text_input.yview)

    text_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    text_scroll.pack(side=tk.RIGHT, fill=tk.Y)

    # ---------- RIGHT SIDE: Format Assistant ---------- #
    right_frame = tk.Frame(main_frame, width=400)
    right_frame.pack(side=tk.RIGHT, fill=tk.Y)

    tk.Label(right_frame, text="Format Assistant", font=("Arial", 12, "bold")).pack(pady=(10, 5))

    tk.Label(right_frame, text="1. How does each question start?").pack(anchor="w")
    question_start_var = tk.StringVar()
    question_start_dropdown = ttk.Combobox(right_frame, textvariable=question_start_var, state="readonly",
                                           values=["bold — e.g., **What is...?**", "question — e.g., Question 1:", "newline — e.g., separated by blank lines"])
    question_start_dropdown.set("newline — e.g., separated by blank lines")
    question_start_dropdown.pack(fill=tk.X)

    tk.Label(right_frame, text="2. How are the options formatted?").pack(anchor="w", pady=(10, 0))
    option_style_var = tk.StringVar()
    option_style_dropdown = ttk.Combobox(right_frame, textvariable=option_style_var, state="readonly",
                                         values=["A) — e.g., A) Option A", "a) — e.g., a) Option A", "· A) — e.g., · A) Option A", "1) — e.g., 1) Option A"])
    option_style_dropdown.set("a) — e.g., a) Option A")
    option_style_dropdown.pack(fill=tk.X)

    tk.Label(right_frame, text="3. What text starts the answer line?").pack(anchor="w", pady=(10, 0))
    answer_prefix_entry = tk.Entry(right_frame)
    answer_prefix_entry.insert(0, '**Answer:**')
    answer_prefix_entry.pack(fill=tk.X)

    tk.Label(right_frame, text="4. What text starts the explanation line?").pack(anchor="w", pady=(10, 0))
    explanation_prefix_entry = tk.Entry(right_frame)
    explanation_prefix_entry.insert(0, '**Explanation:**')
    explanation_prefix_entry.pack(fill=tk.X)

    tk.Button(right_frame, text="Convert to QTI", command=convert, font=("Arial", 12)).pack(pady=20, fill=tk.X)

    error_label = tk.Label(right_frame, text="", font=("Arial", 10, "bold"), fg="#FF4C4C", bg="black",
                           wraplength=350, justify="left", anchor="w")
    error_label.pack(pady=(5, 10), fill=tk.X)

    root.mainloop()

if __name__ == '__main__':
    run_app()
