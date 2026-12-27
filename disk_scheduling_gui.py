
import tkinter as tk
from tkinter import ttk, messagebox
import disk_scheduling as ds

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class DiskSchedulingGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("AI-Based Disk Scheduling System")
        self.root.geometry("1100x850")
        self.root.configure(bg="#eef2f7")

        self.results = None

        # TITLE
        title = tk.Label(
            root,
            text="AI-BASED DISK SCHEDULING SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#172554",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        # DISK CONFIGURATION
        input_frame = tk.LabelFrame(
            root,
            text="Disk Configuration",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=15,
            pady=10
        )
        input_frame.pack(fill="x", padx=20, pady=10)

        self.disk_entry = self.create_input(
            input_frame, "Disk Size:", 0, "200"
        )

        self.head_entry = self.create_input(
            input_frame, "Initial Head Position:", 1, "50"
        )

        self.requests_entry = self.create_input(
            input_frame, "Disk Requests:", 2,
            "82 170 43 140 24 16 190"
        )

        tk.Label(
            input_frame,
            text="Direction:",
            bg="white",
            font=("Arial", 11)
        ).grid(row=3, column=0, sticky="w", pady=5)

        self.direction = ttk.Combobox(
            input_frame,
            values=["L", "R"],
            state="readonly",
            width=25
        )

        self.direction.set("R")
        self.direction.grid(row=3, column=1, pady=5)

        run_button = tk.Button(
            input_frame,
            text="RUN SIMULATION",
            command=self.run_simulation,
            bg="#2563eb",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=8
        )

        run_button.grid(
            row=4, column=0,
            columnspan=2, pady=10
        )

        # AI DECISION
        self.decision_label = tk.Label(
            root,
            text="AI Decision: Waiting for simulation...",
            font=("Arial", 12, "bold"),
            bg="#dbeafe",
            fg="#172554",
            pady=10
        )

        self.decision_label.pack(
            fill="x", padx=20, pady=5
        )

        self.explanation_label = tk.Label(
            root,
            text="",
            font=("Arial", 10),
            bg="#eef2f7",
            wraplength=1000
        )

        self.explanation_label.pack(pady=5)

        # ALGORITHM COMPARISON TABLE
        result_frame = tk.LabelFrame(
            root,
            text="Algorithm Comparison",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=8
        )

        result_frame.pack(
            fill="x", padx=20, pady=5
        )

        self.table = ttk.Treeview(
            result_frame,
            columns=(
                "Algorithm",
                "Order",
                "Movement",
                "Efficiency"
            ),
            show="headings",
            height=4
        )

        self.table.heading(
            "Algorithm", text="Algorithm"
        )

        self.table.heading(
            "Order", text="Service Order"
        )

        self.table.heading(
            "Movement", text="Head Movement"
        )

        self.table.heading(
            "Efficiency", text="Efficiency (%)"
        )

        self.table.column("Algorithm", width=120)
        self.table.column("Order", width=450)
        self.table.column("Movement", width=150)
        self.table.column("Efficiency", width=150)

        self.table.pack(fill="x")

        # STATISTICS
        self.statistics_label = tk.Label(
            root,
            text="Request Statistics will appear here.",
            font=("Arial", 10),
            bg="white",
            justify="left",
            anchor="w",
            padx=15,
            pady=8
        )

        self.statistics_label.pack(
            fill="x", padx=20, pady=5
        )

        # CSV EXPORT BUTTON
        export_button = tk.Button(
            root,
            text="EXPORT CSV REPORT",
            command=self.export_report,
            bg="#15803d",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=8
        )

        export_button.pack(pady=5)

        # GRAPH
        self.graph_frame = tk.LabelFrame(
            root,
            text="Performance Graph",
            font=("Arial", 12, "bold"),
            bg="white"
        )

        self.graph_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

    # INPUT CREATION
    def create_input(self, parent, label, row, default):

        tk.Label(
            parent,
            text=label,
            bg="white",
            font=("Arial", 11)
        ).grid(
            row=row,
            column=0,
            sticky="w",
            pady=5
        )

        entry = tk.Entry(parent, width=28)
        entry.insert(0, default)

        entry.grid(
            row=row,
            column=1,
            pady=5
        )

        return entry

    # RUN SIMULATION
    def run_simulation(self):

        try:

            disk_size = int(self.disk_entry.get())

            head = int(self.head_entry.get())

            requests = list(
                map(
                    int,
                    self.requests_entry.get().split()
                )
            )

            direction = self.direction.get()

            # VALIDATION
            if disk_size < 2:
                raise ValueError(
                    "Disk size must be at least 2."
                )

            if not requests:
                raise ValueError(
                    "Enter at least one disk request."
                )

            if not 0 <= head < disk_size:
                raise ValueError(
                    "Invalid initial head position."
                )

            if any(
                r < 0 or r >= disk_size
                for r in requests
            ):
                raise ValueError(
                    "A request is outside the disk range."
                )

            if direction not in ["L", "R"]:
                raise ValueError(
                    "Select a valid direction."
                )

            # AI DECISION
            selected, explanation = ds.choose_strategy(
                requests,
                disk_size
            )

            self.decision_label.config(
                text=f"AI Selected Algorithm: {selected}"
            )

            self.explanation_label.config(
                text=explanation
            )

            # EXECUTE FOUR ALGORITHMS
            results = [

                ("FCFS", ds.fcfs(requests, head)),

                ("SSTF", ds.sstf(requests, head)),

                ("SCAN", ds.scan(
                    requests, head,
                    disk_size, direction
                )),

                ("LOOK", ds.look(
                    requests, head, direction
                ))

            ]

            self.results = results

            # PERFORMANCE COMPARISON
            movements = [
                result[1]
                for name, result in results
            ]

            best = min(movements)

            # CLEAR OLD TABLE
            for item in self.table.get_children():
                self.table.delete(item)

            # DISPLAY RESULTS
            for name, result in results:

                order, total = result

                efficiency = (
                    (best / total) * 100
                    if total else 100
                )

                self.table.insert(
                    "",
                    "end",
                    values=(
                        name,
                        str(order),
                        total,
                        round(efficiency, 2)
                    )
                )

            # REQUEST STATISTICS
            self.statistics_label.config(
                text=(
                    f"Total Requests: {len(requests)}\n"
                    f"Minimum Cylinder: {min(requests)}\n"
                    f"Maximum Cylinder: {max(requests)}\n"
                    f"Average Cylinder: "
                    f"{round(sum(requests) / len(requests), 2)}\n"
                    f"Initial Head Position: {head}\n"
                    f"Request Spread: "
                    f"{max(requests) - min(requests)}\n"
                    f"Minimum Head Movement: {best} cylinders"
                )
            )

            # DISPLAY GRAPH
            self.show_graph(results, head)

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

    # GRAPH GENERATION
    def show_graph(self, results, head):

        for widget in self.graph_frame.winfo_children():
            widget.destroy()

        figure = Figure(
            figsize=(9, 2.5),
            dpi=100
        )

        axis = figure.add_subplot(111)

        for name, result in results:

            order = result[0]

            positions = [head] + order

            steps = list(range(len(positions)))

            axis.plot(
                steps,
                positions,
                marker="o",
                label=name
            )

        axis.set_title(
            "Disk Scheduling Algorithm Comparison"
        )

        axis.set_xlabel("Request Sequence")

        axis.set_ylabel("Cylinder Position")

        axis.grid(True)

        axis.legend()

        figure.tight_layout()

        canvas = FigureCanvasTkAgg(
            figure,
            master=self.graph_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    # CSV REPORT EXPORT
    def export_report(self):

        if self.results is None:

            messagebox.showwarning(
                "Warning",
                "Run the simulation before exporting the report."
            )

            return

        try:

            ds.generate_report(self.results)

            messagebox.showinfo(
                "Success",
                "CSV report generated successfully!\n\n"
                "Check disk_scheduling_report.csv "
                "in your project folder."
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )


# MAIN PROGRAM
if __name__ == "__main__":

    root = tk.Tk()

    app = DiskSchedulingGUI(root)

    root.mainloop()
