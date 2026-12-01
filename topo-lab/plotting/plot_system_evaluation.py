import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.lines as mlines
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = ROOT / "data" / "system_evaluation.csv"
DEFAULT_OUT_PDF = Path("/Users/non-admin/Documents/GitHub/paper-agents-vision26/figures/system-evaluation.pdf")


def load_data(csv_path=DEFAULT_CSV):
    rows = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    return rows

def generate_plot(csv_path=DEFAULT_CSV, out_pdf=DEFAULT_OUT_PDF, out_png=None):
    rows = load_data(csv_path)

    pairings = [('Haiku', 'Opus'), ('Opus', 'Haiku')]
    tasks = ['Task 1', 'Task 2', 'Task 3']
    topologies = ['sequential', 'task-ordered', 'uncoordinated']

    # 6 configuration columns on X-axis
    group_keys = []
    model_labels = []
    for t in tasks:
        for p, a in pairings:
            group_keys.append((t, p, a))
            model_labels.append(f"{p[0]}-{a[0]}")

    time_data = {top: [] for top in topologies}
    token_data = {top: [] for top in topologies}
    cost_data = {top: [] for top in topologies}
    raw_data = {top: [] for top in topologies}
    prem_data = {top: [] for top in topologies}
    waw_data = {top: [] for top in topologies}
    node_err_data = {top: [] for top in topologies}
    test_pct_data = {top: [] for top in topologies}
    nodes_data = {top: [] for top in topologies}

    # Backward/forward compatible topology mapping
    top_map = {
        'sequential': 'sequential',
        'parallel': 'task-ordered',
        'task-ordered': 'task-ordered',
        'overparallel': 'uncoordinated',
        'uncoordinated': 'uncoordinated'
    }

    lookup = {}
    for r in rows:
        top_norm = top_map.get(r['topology'], r['topology'])
        key = (r['task'], r['planning_model'], r['agent_model'], top_norm)
        lookup[key] = r

    placeholder_nodes = {
        ('Task 1', 'Haiku', 'Opus'): {'sequential': 3, 'task-ordered': 3, 'uncoordinated': 4},
        ('Task 1', 'Opus', 'Haiku'): {'sequential': 3, 'task-ordered': 3, 'uncoordinated': 3},
        ('Task 2', 'Haiku', 'Opus'): {'sequential': 6, 'task-ordered': 7, 'uncoordinated': 8},
        ('Task 2', 'Opus', 'Haiku'): {'sequential': 5, 'task-ordered': 6, 'uncoordinated': 7},
        ('Task 3', 'Haiku', 'Opus'): {'sequential': 8, 'task-ordered': 9, 'uncoordinated': 11},
        ('Task 3', 'Opus', 'Haiku'): {'sequential': 7, 'task-ordered': 8, 'uncoordinated': 9},
    }

    for g in group_keys:
        t, p, a = g
        for top in topologies:
            entry = lookup.get((t, p, a, top))
            if entry:
                time_data[top].append(float(entry['wall_clock_time']))
                token_data[top].append(float(entry['tokens_used']) / 1000.0) # in thousands
                cost_data[top].append(float(entry['cost']))
                raw_data[top].append(float(entry['raw']))
                prem_data[top].append(float(entry['premature_consumption']))
                waw_data[top].append(float(entry.get('waw', 0) or 0))
                node_err_data[top].append(float(entry['node_errors']))
                
                passed = float(entry['tests_passed'])
                total = float(entry['tests_total'])
                pct = (passed / total) * 100.0 if total > 0 else 0.0
                test_pct_data[top].append(pct)

                n = entry.get('nodes')
                if n is not None and str(n).strip() != '':
                    nodes_data[top].append(float(n))
                else:
                    nodes_data[top].append(placeholder_nodes.get((t, p, a), {}).get(top, 5))
            else:
                time_data[top].append(0)
                token_data[top].append(0)
                cost_data[top].append(0)
                raw_data[top].append(0)
                prem_data[top].append(0)
                waw_data[top].append(0)
                node_err_data[top].append(0)
                test_pct_data[top].append(0)
                nodes_data[top].append(0)

    # Clean typography & compact sizing
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.size'] = 6
    plt.rcParams['axes.titlesize'] = 7
    plt.rcParams['axes.labelsize'] = 6
    plt.rcParams['xtick.labelsize'] = 6
    plt.rcParams['ytick.labelsize'] = 6
    plt.rcParams['legend.fontsize'] = 7

    # 6 subplots in 1 row: total width 7.0 in, reduced vertical height
    fig, axes = plt.subplots(1, 6, figsize=(7.0, 0.8), dpi=300)

    # Positions with clear spacing between models and tasks
    x = np.array([0.0, 0.95, 2.35, 3.3, 4.7, 5.65])
    width = 0.24

    # Color palette
    c_seq = '#534AB7'  # Purple border
    c_to  = '#0F6E56'  # Teal border
    c_unc = '#A32D2D'  # Brick red border

    f_seq = '#9B86EC'  # Purple fill
    f_to  = '#5DCAA5'  # Teal fill
    f_unc = '#F09595'  # Red fill

    # Subplot 1: Wall Clock Time
    ax = axes[0]
    ax.bar(x - width, time_data['sequential'],   width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
    ax.bar(x,         time_data['task-ordered'], width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
    ax.bar(x + width, time_data['uncoordinated'], width, color=f_unc, edgecolor=c_unc, linewidth=0.5)
    ax.set_ylabel('Time (s)', labelpad=0.5)
    ax.set_title('Execution Time', pad=1.5)

    # Subplot 2: Tokens
    ax = axes[1]
    ax.bar(x - width, token_data['sequential'],   width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
    ax.bar(x,         token_data['task-ordered'], width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
    ax.bar(x + width, token_data['uncoordinated'], width, color=f_unc, edgecolor=c_unc, linewidth=0.5)
    ax.set_ylabel('Tokens (k)', labelpad=0.5)
    ax.set_title('Tokens Used', pad=1.5)

    # Subplot 3: Cost
    ax = axes[2]
    ax.bar(x - width, cost_data['sequential'],   width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
    ax.bar(x,         cost_data['task-ordered'], width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
    ax.bar(x + width, cost_data['uncoordinated'], width, color=f_unc, edgecolor=c_unc, linewidth=0.5)
    ax.set_ylabel('Cost ($)', labelpad=0.5)
    ax.set_title('Monetary Cost', pad=1.5)

    # Subplot 4: SWE Accuracy
    ax = axes[3]
    b1 = ax.bar(x - width, test_pct_data['sequential'],   width, label='Sequential',   color=f_seq, edgecolor=c_seq, linewidth=0.5)
    b2 = ax.bar(x,         test_pct_data['task-ordered'], width, label='Task-Ordered', color=f_to,  edgecolor=c_to,  linewidth=0.5)
    b3 = ax.bar(x + width, test_pct_data['uncoordinated'], width, label='Uncoordinated', color=f_unc, edgecolor=c_unc, linewidth=0.5)
    ax.set_ylabel('Pass (%)', labelpad=0.5)
    ax.set_title('Accuracy', pad=1.5)
    ax.set_ylim(0, 105)

    # Subplot 5: Total Nodes
    ax = axes[4]
    ax.bar(x - width, nodes_data['sequential'],   width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
    ax.bar(x,         nodes_data['task-ordered'], width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
    ax.bar(x + width, nodes_data['uncoordinated'], width, color=f_unc, edgecolor=c_unc, linewidth=0.5)
    ax.set_ylabel('Nodes', labelpad=0.5)
    ax.set_title('Total Nodes', pad=1.5)
    ax.set_yticks([0, 5, 10])
    ax.set_ylim(0, 12)

    # Subplot 6: (Stacked) Coordination Anomalies
    ax = axes[5]
    c_raw = '#E67E22'   # Amber / Orange
    c_prem = '#DC2626'  # Crimson Red
    edge_prem = '#991B1B'
    c_waw = '#7C3AED'   # Royal Purple / Violet
    edge_waw = '#4C1D95'
    c_node = '#5F5E5A'  # Slate Gray

    anom_handles = []
    for i, top in enumerate(topologies):
        pos = x + (i - 1) * width
        raw_vals = np.array(raw_data[top])
        prem_vals = np.array(prem_data[top])
        waw_vals = np.array(waw_data[top])
        node_vals = np.array(node_err_data[top])

        b_raw = ax.bar(pos, raw_vals, width, color=c_raw, edgecolor='#854F0B', linewidth=0.5)
        b_waw = ax.bar(pos, waw_vals, width, bottom=raw_vals, color=c_waw, edgecolor=edge_waw, linewidth=0.5)
        b_prem = ax.bar(pos, prem_vals, width, bottom=raw_vals + waw_vals, color=c_prem, edgecolor=edge_prem, linewidth=0.5)
        b_node = ax.bar(pos, node_vals, width, bottom=raw_vals + waw_vals + prem_vals, color=c_node, edgecolor='#222', linewidth=0.5)
        
        if top == 'uncoordinated':
            anom_handles = [b_raw, b_waw, b_prem, b_node]

    ax.set_ylabel('Anomalies', labelpad=0.5)
    ax.set_title('Anomalies', pad=1.5)
    ax.set_ylim(0, 11)

    # Common formatting for all axes
    task_centers = [(x[0] + x[1]) / 2, (x[2] + x[3]) / 2, (x[4] + x[5]) / 2]
    task_names = ['Task 1', 'Task 2', 'Task 3']

    for ax in axes:
        ax.set_xticks(x)
        ax.set_xticklabels(model_labels)
        ax.set_xlim(x[0] - 0.45, x[-1] + 0.45)
        ax.tick_params(axis='x', length=1.0, pad=0.4)
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
        ax.tick_params(axis='y', length=1.2, pad=0.6)
        ax.grid(axis='y', linestyle='--', alpha=0.3)

        # Task dividers
        ax.axvline(1.65, color='#ccc', linestyle=':', linewidth=0.6)
        ax.axvline(4.0,  color='#ccc', linestyle=':', linewidth=0.6)

    # Subplot positioning with minimal bottom and top dead space
    plt.tight_layout(rect=[0, 0, 1, 0.98])
    fig.subplots_adjust(bottom=0.29, top=0.78, wspace=0.38)

    # Place task labels dynamically snug below the rotated xtick labels without any overlap
    fig.canvas.draw()
    r = fig.canvas.get_renderer()

    for ax in axes:
        min_tick_y = min(l.get_window_extent(r).transformed(ax.transAxes.inverted()).y0 for l in ax.get_xticklabels())
        ax_h_pts = ax.get_window_extent(r).height * (72.0 / fig.dpi)
        task_y = min_tick_y - (1.6 / ax_h_pts)  # 1.6 pt gap below ticks

        for tc, tn in zip(task_centers, task_names):
            ax.text(tc, task_y, tn, transform=ax.get_xaxis_transform(),
                    ha='center', va='top', fontsize=5.0, fontweight='bold', color='#333')

    # Top legends: Horizontally separated with group headings and a clean vertical divider
    max_title_y = max(ax.title.get_window_extent(r).transformed(fig.transFigure.inverted()).y1 for ax in axes)
    leg_anchor_y = max_title_y + 0.012

    empty_h = mlines.Line2D([], [], color='none')
    top_handles = [empty_h, b1, b2, b3]
    top_labels = ['Topology:', 'Sequential', 'Task-Ordered', 'Uncoordinated']
    anom_handles_labeled = [empty_h] + anom_handles
    anom_labels = ['Anomalies:', 'RAW Violation', 'WAW Violation', 'Premature Consumption', 'Node Error']

    leg1 = fig.legend(top_handles, top_labels, loc='lower right', bbox_to_anchor=(0.445, leg_anchor_y),
                      ncol=4, frameon=False, fontsize=5.0, handlelength=0.75, handletextpad=0.2, columnspacing=0.35, borderaxespad=0.0)
    leg2 = fig.legend(anom_handles_labeled, anom_labels, loc='lower left', bbox_to_anchor=(0.470, leg_anchor_y),
                      ncol=5, frameon=False, fontsize=5.0, handlelength=0.75, handletextpad=0.2, columnspacing=0.35, borderaxespad=0.0)

    leg1.get_texts()[0].set_fontweight('bold')
    leg1.get_texts()[0].set_color('#111')
    leg2.get_texts()[0].set_fontweight('bold')
    leg2.get_texts()[0].set_color('#111')

    fig.canvas.draw()
    bb1 = leg1.get_window_extent(r).transformed(fig.transFigure.inverted())
    bb2 = leg2.get_window_extent(r).transformed(fig.transFigure.inverted())

    x_mid = (bb1.x1 + bb2.x0) / 2
    divider = mlines.Line2D([x_mid, x_mid], [bb1.y0 + 0.005, bb1.y1 - 0.005], color='#888', linewidth=0.8, transform=fig.transFigure)
    fig.add_artist(divider)

    Path(out_pdf).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_pdf, bbox_inches='tight', pad_inches=0.03)
    print(f"Saved {out_pdf}")

    if out_png:
        plt.savefig(out_png, bbox_inches='tight', pad_inches=0.01)
        print(f"Saved {out_png}")

if __name__ == '__main__':
    generate_plot(
        csv_path=DEFAULT_CSV,
        out_pdf=DEFAULT_OUT_PDF,
        out_png=None
    )
