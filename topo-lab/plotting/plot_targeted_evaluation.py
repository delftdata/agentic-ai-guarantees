import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.lines as mlines
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = ROOT / "data" / "targeted_evaluation.csv"
DEFAULT_OUT_PDF = Path("/Users/non-admin/Documents/GitHub/paper-agents-vision26/figures/hand-written-plans.pdf")


def load_data(csv_path=DEFAULT_CSV):
    rows = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    return rows


def generate_task4_plot(csv_path=DEFAULT_CSV, out_pdf=DEFAULT_OUT_PDF, out_png=None, layout="1row_4sub"):
    rows = load_data(csv_path)

    tasks = ['Task 4', 'Task 5']
    models = ['Haiku', 'Opus']
    group_keys = [(t, m) for t in tasks for m in models]
    topologies = ['sequential', 'task-ordered', 'uncoordinated', 'conflict-ordered']

    time_d = {top: [] for top in topologies}
    cost_d = {top: [] for top in topologies}
    token_d = {top: [] for top in topologies}
    acc_d = {top: [] for top in topologies}
    raw_d = {top: [] for top in topologies}
    prem_d = {top: [] for top in topologies}
    waw_d = {top: [] for top in topologies}
    node_d = {top: [] for top in topologies}

    top_map = {
        'sequential': 'sequential',
        'parallel': 'task-ordered',
        'task-ordered': 'task-ordered',
        'overparallel': 'uncoordinated',
        'uncoordinated': 'uncoordinated',
        'ordered-parallel': 'conflict-ordered',
        'conflict-ordered': 'conflict-ordered'
    }

    lookup = {(r['task'], r['agent_model'], top_map.get(r['topology'], r['topology'])): r for r in rows}

    for t, m in group_keys:
        for top in topologies:
            e = lookup[(t, m, top)]
            time_d[top].append(float(e['wall_clock_time']))
            cost_d[top].append(float(e['cost']))
            token_d[top].append(float(e['tokens_used']) / 1000.0)
            acc_d[top].append((float(e['tests_passed']) / float(e['tests_total'])) * 100.0)
            raw_d[top].append(float(e['raw']))
            prem_d[top].append(float(e.get('premature_consumption', 0) or 0))
            waw_d[top].append(float(e['waw']))
            node_d[top].append(float(e['node_errors']))

    # Clean typography & compact sizing
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.size'] = 7
    plt.rcParams['axes.titlesize'] = 8
    plt.rcParams['axes.labelsize'] = 7
    plt.rcParams['xtick.labelsize'] = 7
    plt.rcParams['ytick.labelsize'] = 7
    plt.rcParams['legend.fontsize'] = 8
    plt.rcParams['hatch.linewidth'] = 0.45
    plt.rcParams['axes.linewidth'] = 0.45
    c_seq, c_to, c_unc, c_co = '#994800', '#11466B', '#7C1415', '#155715'
    f_seq, f_to, f_unc, f_co = '#FF993E', '#4C92C3', '#DF5253', '#56B356'

    c_raw = '#E67E22'  # Amber
    c_prem = '#DC2626' # Crimson Red
    edge_prem = '#991B1B'
    c_waw = '#7C3AED'  # Royal Purple / Violet
    edge_waw = '#4C1D95'
    c_node = '#5F5E5A' # Slate Gray

    if layout == "1row_4sub":
        # 1 row with 4 subplots in single column (width 3.33 in, height 1.05 in)
        plt.rcParams['font.size'] = 6
        fig, axes = plt.subplots(1, 4, figsize=(3.33, 1.05), dpi=300)
        x = np.array([0.0, 0.85, 1.90, 2.75])
        width = 0.19
        offsets = {
            'sequential': -1.5 * width,
            'task-ordered': -0.5 * width,
            'uncoordinated': 0.5 * width,
            'conflict-ordered': 1.5 * width,
        }
        top_fill = {'sequential': f_seq, 'task-ordered': f_to, 'uncoordinated': f_unc, 'conflict-ordered': f_co}
        top_edge = {'sequential': c_seq, 'task-ordered': c_to, 'uncoordinated': c_unc, 'conflict-ordered': c_co}
        top_lbls = {'sequential': 'Sequential', 'task-ordered': 'Task-Ordered', 'uncoordinated': 'Uncoordinated', 'conflict-ordered': 'Conflict-Ordered'}

        # Exec. Time
        for top in topologies:
            axes[0].bar(x + offsets[top], time_d[top], width, color=top_fill[top], edgecolor='black', linewidth=0.4)
        axes[0].set_ylabel('Time (s)', fontsize=6.0)
        axes[0].yaxis.set_label_coords(-0.22, 0.25)
        axes[0].set_title('Exec. Time', pad=1.5, fontsize=7.0)
        axes[0].set_ylim(0, 130)
        axes[0].set_yticks([0, 50, 100])

        # Cost (in cents)
        for top in topologies:
            axes[1].bar(x + offsets[top], [c * 100.0 for c in cost_d[top]], width, color=top_fill[top], edgecolor='black', linewidth=0.4)
        axes[1].set_ylabel('Cost (¢)', fontsize=6.0)
        axes[1].yaxis.set_label_coords(-0.27, 0.34)
        axes[1].set_title('Cost', pad=1.5, fontsize=7.0)
        axes[1].set_ylim(0, 105)
        axes[1].set_yticks([0, 50, 100])

        # Accuracy
        top_bars = []
        for top in topologies:
            top_bars.append(axes[2].bar(x + offsets[top], acc_d[top], width, label=top_lbls[top], color=top_fill[top], edgecolor='black', linewidth=0.4))
        b1, b2, b3, b4 = top_bars
        axes[2].set_ylabel('Pass (%)', fontsize=6.0)
        axes[2].yaxis.set_label_coords(-0.24, 0.34)
        axes[2].set_title('Accuracy', pad=1.5, fontsize=7.0)
        axes[2].set_ylim(0, 105)
        axes[2].set_yticks([0, 50, 100])

        # Anomalies (topology colors + softer hatches + black outlines)
        for top in topologies:
            pos = x + offsets[top]
            r_v = np.array(raw_d[top])
            p_v = np.array(prem_d[top])
            w_v = np.array(waw_d[top])
            n_v = np.array(node_d[top])
            fc, ec = top_fill[top], top_edge[top]
            for vals, btm, ht in [
                (r_v, None, '\\\\\\\\\\\\'),
                (w_v, r_v, '///////'),
                (n_v, r_v + w_v, None),
                (p_v, r_v + w_v + n_v, 'xxxxxx'),
            ]:
                axes[3].bar(pos, vals, width, bottom=btm, color=fc, edgecolor=ec, linewidth=0, hatch=ht)
                axes[3].bar(pos, vals, width, bottom=btm, color='none', edgecolor='black', linewidth=0.4)

        anom_handles = [
            mpatches.Patch(facecolor='#E5E7EB', edgecolor='#4B5563', linewidth=0.4, hatch='\\\\\\\\\\\\'),
            mpatches.Patch(facecolor='#E5E7EB', edgecolor='#4B5563', linewidth=0.4, hatch='///////'),
            mpatches.Patch(facecolor='#E5E7EB', edgecolor='#4B5563', linewidth=0.4, hatch=''),
            mpatches.Patch(facecolor='#E5E7EB', edgecolor='#4B5563', linewidth=0.4, hatch='xxxxxx'),
        ]

        axes[3].set_ylabel('Anomalies', labelpad=0.5, fontsize=6.0)
        axes[3].set_title('Anomalies', pad=1.5, fontsize=7.0)
        axes[3].set_ylim(0, 14.5)
        axes[3].set_yticks([0, 5, 10])

        task_centers = [(x[0] + x[1]) / 2, (x[2] + x[3]) / 2]
        for ax in axes:
            ax.set_xticks(x)
            ax.set_xticklabels(['H', 'O', 'H', 'O'], fontsize=5.2)
            ax.set_xlim(-0.44, 3.19)
            ax.axvline(1.375, color='#CCCCCC', linestyle=':', linewidth=0.6)
            ax.tick_params(axis='x', length=1.2, pad=0.8)
            ax.tick_params(axis='y', length=1.2, pad=0.4, labelsize=6.0)
            ax.grid(axis='y', linestyle='--', alpha=0.3)
            for center, tname in zip(task_centers, ['Task 4', 'Task 5']):
                ax.text(center, -0.22, tname, transform=ax.get_xaxis_transform(),
                        ha='center', va='top', fontsize=5.2, fontweight='bold', color='#333')

        plt.tight_layout(rect=[0, 0, 1, 0.98])
        fig.subplots_adjust(bottom=0.25, top=0.66, wspace=0.48)

        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        max_title_y = max(ax.title.get_window_extent(r).transformed(fig.transFigure.inverted()).y1 for ax in axes)

        empty_h = mlines.Line2D([], [], color='none')
        top_handles = [empty_h, b1, b2, b3, b4]
        top_labels = ['Topology:', 'Sequential', 'Task-Ordered', 'Uncoordinated', 'Conflict-Ordered']
        anom_handles_labeled = [empty_h] + anom_handles
        anom_labels = ['Anomalies:', 'RAW Violation', 'WAW Violation', 'Node Error', 'Premature Consumption']

        leg2 = fig.legend(anom_handles_labeled, anom_labels, loc='lower center', bbox_to_anchor=(0.5, max_title_y + 0.012),
                          ncol=5, frameon=False, fontsize=4.5, handlelength=0.9, handletextpad=0.2, columnspacing=0.18, borderaxespad=0.0)
        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        bb2 = leg2.get_window_extent(r).transformed(fig.transFigure.inverted())

        leg1 = fig.legend(top_handles, top_labels, loc='lower center', bbox_to_anchor=(0.5, bb2.y1 + 0.008),
                          ncol=5, frameon=False, fontsize=4.5, handlelength=0.6, handletextpad=0.18, columnspacing=0.20, borderaxespad=0.0)

        leg1.get_texts()[0].set_fontweight('bold')
        leg1.get_texts()[0].set_color('#111')
        leg2.get_texts()[0].set_fontweight('bold')
        leg2.get_texts()[0].set_color('#111')

    elif layout == "1row_3sub":
        # 1 row with 3 subplots in single column (width 3.33 in, height 1.25 in)
        plt.rcParams['font.size'] = 5.8
        fig, axes = plt.subplots(1, 3, figsize=(3.33, 1.25), dpi=300)
        x = np.array([0.0, 0.9])
        width = 0.22

        # Exec. Time
        axes[0].bar(x - width, time_d['sequential'],       width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
        axes[0].bar(x,         time_d['task-ordered'],     width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
        axes[0].bar(x + width, time_d['conflict-ordered'], width, color=f_co,  edgecolor=c_co,  linewidth=0.5)
        axes[0].set_ylabel('Time (s)', labelpad=0.5, fontsize=5.6)
        axes[0].set_title('Exec. Time', pad=2.0, fontsize=6.0)

        # Accuracy
        b1 = axes[1].bar(x - width, acc_d['sequential'],       width, label='Sequential',   color=f_seq, edgecolor=c_seq, linewidth=0.5)
        b2 = axes[1].bar(x,         acc_d['task-ordered'],     width, label='Task-Ordered', color=f_to,  edgecolor=c_to,  linewidth=0.5)
        b3 = axes[1].bar(x + width, acc_d['conflict-ordered'], width, label='Conflict-Ord.', color=f_co,  edgecolor=c_co,  linewidth=0.5)
        axes[1].set_ylabel('Passed (%)', labelpad=0.5, fontsize=5.6)
        axes[1].set_title('Accuracy', pad=2.0, fontsize=6.0)
        axes[1].set_ylim(0, 105)

        # Anomalies
        anom_handles = []
        for i, top in enumerate(topologies):
            pos = x + (i - 1) * width
            r_v = np.array(raw_d[top])
            p_v = np.array(prem_d[top])
            w_v = np.array(waw_d[top])
            n_v = np.array(node_d[top])
            b_r = axes[2].bar(pos, r_v, width, color=c_raw, edgecolor='#854F0B', linewidth=0.5)
            b_p = axes[2].bar(pos, p_v, width, bottom=r_v, color=c_prem, edgecolor=edge_prem, linewidth=0.5)
            b_w = axes[2].bar(pos, w_v, width, bottom=r_v + p_v, color=c_waw, edgecolor=edge_waw, linewidth=0.5)
            b_n = axes[2].bar(pos, n_v, width, bottom=r_v + p_v + w_v, color=c_node, edgecolor='#222', linewidth=0.5)
            if top == 'task-ordered':
                anom_handles = [b_r, b_p, b_w, b_n]

        axes[2].set_ylabel('Anomalies', labelpad=0.5, fontsize=5.6)
        axes[2].set_title('Anomalies', pad=2.0, fontsize=6.0)
        axes[2].set_ylim(0, 3.5)
        axes[2].yaxis.set_major_locator(plt.MaxNLocator(integer=True))

        for ax in axes:
            ax.set_xticks(x)
            ax.set_xticklabels(['Haiku', 'Opus'], fontsize=5.6)
            ax.set_xlim(-0.45, 1.35)
            ax.tick_params(axis='x', length=1.2, pad=1.0)
            ax.tick_params(axis='y', length=1.2, pad=0.6, labelsize=5.2)
            ax.grid(axis='y', linestyle='--', alpha=0.3)

        plt.tight_layout(rect=[0, 0, 1, 0.98])
        fig.subplots_adjust(bottom=0.18, top=0.74, wspace=0.38)

        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        max_title_y = max(ax.title.get_window_extent(r).transformed(fig.transFigure.inverted()).y1 for ax in axes)
        leg_anchor_y = max_title_y + 0.015

        empty_h = mlines.Line2D([], [], color='none')
        top_handles = [empty_h, b1, b2, b3]
        top_labels = ['Topology:', 'Sequential', 'Task-Ordered', 'Conflict-Ordered']
        anom_handles_labeled = [empty_h] + anom_handles
        anom_labels = ['Anomalies:', 'RAW Violation', 'WAW Violation', 'Node Error', 'Premature Consumption']

        leg1 = fig.legend(top_handles, top_labels, loc='lower right', bbox_to_anchor=(0.505, leg_anchor_y),
                          ncol=4, frameon=False, fontsize=4.8, handlelength=0.7, handletextpad=0.2, columnspacing=0.35, borderaxespad=0.0)
        leg2 = fig.legend(anom_handles_labeled, anom_labels, loc='lower left', bbox_to_anchor=(0.535, leg_anchor_y),
                          ncol=5, frameon=False, fontsize=4.8, handlelength=0.7, handletextpad=0.2, columnspacing=0.35, borderaxespad=0.0)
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

    else:
        # Fallback 2x2 grid
        plt.rcParams['font.size'] = 5.8
        fig, axes = plt.subplots(2, 2, figsize=(3.33, 1.82), dpi=300)
        x = np.array([0.0, 0.9])
        width = 0.22

        axes[0, 0].bar(x - width, time_d['sequential'],       width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
        axes[0, 0].bar(x,         time_d['task-ordered'],     width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
        axes[0, 0].bar(x + width, time_d['conflict-ordered'], width, color=f_co,  edgecolor=c_co,  linewidth=0.5)
        axes[0, 0].set_ylabel('Time (s)', labelpad=0.5)
        axes[0, 0].set_title('Exec. Time', pad=1.5)

        axes[0, 1].bar(x - width, cost_d['sequential'],       width, color=f_seq, edgecolor=c_seq, linewidth=0.5)
        axes[0, 1].bar(x,         cost_d['task-ordered'],     width, color=f_to,  edgecolor=c_to,  linewidth=0.5)
        axes[0, 1].bar(x + width, cost_d['conflict-ordered'], width, color=f_co,  edgecolor=c_co,  linewidth=0.5)
        axes[0, 1].set_ylabel('Cost ($)', labelpad=0.5)
        axes[0, 1].set_title('Cost', pad=1.5)

        b1 = axes[1, 0].bar(x - width, acc_d['sequential'],       width, label='Sequential',   color=f_seq, edgecolor=c_seq, linewidth=0.5)
        b2 = axes[1, 0].bar(x,         acc_d['task-ordered'],     width, label='Task-Ordered', color=f_to,  edgecolor=c_to,  linewidth=0.5)
        b3 = axes[1, 0].bar(x + width, acc_d['conflict-ordered'], width, label='Conflict-Ord.', color=f_co,  edgecolor=c_co,  linewidth=0.5)
        axes[1, 0].set_ylabel('Passed (%)', labelpad=0.5)
        axes[1, 0].set_title('Accuracy', pad=1.5)
        axes[1, 0].set_ylim(0, 105)

        anom_handles = []
        for i, top in enumerate(topologies):
            pos = x + (i - 1) * width
            r_v = np.array(raw_d[top])
            p_v = np.array(prem_d[top])
            w_v = np.array(waw_d[top])
            n_v = np.array(node_d[top])
            b_r = axes[1, 1].bar(pos, r_v, width, color=c_raw, edgecolor='#854F0B', linewidth=0.5)
            b_p = axes[1, 1].bar(pos, p_v, width, bottom=r_v, color=c_prem, edgecolor=edge_prem, linewidth=0.5)
            b_w = axes[1, 1].bar(pos, w_v, width, bottom=r_v + p_v, color=c_waw, edgecolor=edge_waw, linewidth=0.5)
            b_n = axes[1, 1].bar(pos, n_v, width, bottom=r_v + p_v + w_v, color=c_node, edgecolor='#222', linewidth=0.5)
            if top == 'task-ordered':
                anom_handles = [b_r, b_p, b_w, b_n]

        axes[1, 1].set_ylabel('Anomalies', labelpad=0.5)
        axes[1, 1].set_title('Anomalies', pad=1.5)
        axes[1, 1].set_ylim(0, 3.5)
        axes[1, 1].yaxis.set_major_locator(plt.MaxNLocator(integer=True))

        for ax in axes.flat:
            ax.set_xticks(x)
            ax.set_xticklabels(['Haiku', 'Opus'], fontsize=5.6)
            ax.set_xlim(-0.45, 1.35)
            ax.tick_params(axis='x', length=1.2, pad=1.0)
            ax.tick_params(axis='y', length=1.2, pad=0.6)
            ax.grid(axis='y', linestyle='--', alpha=0.3)

        plt.tight_layout(rect=[0, 0, 1, 0.98])
        fig.subplots_adjust(bottom=0.09, top=0.86, hspace=0.36, wspace=0.34)

        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        max_title_y = max(axes[0, 0].title.get_window_extent(r).transformed(fig.transFigure.inverted()).y1,
                          axes[0, 1].title.get_window_extent(r).transformed(fig.transFigure.inverted()).y1)
        leg_anchor_y = max_title_y + 0.015

        top_handles = [b1, b2, b3]
        top_labels = ['Sequential', 'Task-Ordered', 'Conflict-Ordered']
        anom_labels = ['RAW Violation', 'Premature Consumption', 'WAW Conflict', 'Node Error']

        leg1 = fig.legend(top_handles, top_labels, loc='lower right', bbox_to_anchor=(0.505, leg_anchor_y),
                          ncol=3, frameon=False, fontsize=5.1, handlelength=0.75, handletextpad=0.2, columnspacing=0.45, borderaxespad=0.0)
        leg2 = fig.legend(anom_handles, anom_labels, loc='lower left', bbox_to_anchor=(0.535, leg_anchor_y),
                          ncol=4, frameon=False, fontsize=5.1, handlelength=0.75, handletextpad=0.2, columnspacing=0.45, borderaxespad=0.0)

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
    generate_task4_plot(
        csv_path=DEFAULT_CSV,
        out_pdf=DEFAULT_OUT_PDF,
        out_png=None,
        layout="1row_4sub"
    )
