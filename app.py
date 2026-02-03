# -*- coding: utf-8 -*-
"""Subwiz 子域名发现 WebUI 演示（不加载真实模型权重）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：Subwiz 已就绪（演示模式，未加载真实权重）"


def fake_discover(subdomains_text: str, num_predictions: int) -> tuple[str, str]:
    """模拟子域名发现并返回预测列表与可视化说明。"""
    if not (subdomains_text or "").strip():
        return "—", "请输入已知子域名列表（每行一个），例如：\n  test.example.com\n  api.example.com"
    n = min(max(int(num_predictions) if num_predictions else 500, 1), 1000)
    lines = [
        "[演示] 已根据输入子域名进行模式分析（未加载真实模型）。",
        f"请求预测数量：{n}",
        "",
        "预测子域名示例（占位）：",
        "  mail.example.com",
        "  dev.example.com",
        "  staging.example.com",
        "  ...",
        "",
        "加载真实 Subwiz 模型后，将在此显示基于 beam search 的实际预测结果。",
    ]
    return "预测完成（演示）", "\n".join(lines)


def build_ui():
    with gr.Blocks(title="Subwiz 子域名发现 WebUI") as demo:
        gr.Markdown("## Subwiz · 子域名发现 WebUI 演示")
        gr.Markdown(
            "本界面以交互方式展示 Subwiz 在子域名发现任务中的典型使用流程，"
            "包括模型加载状态与预测结果的可视化展示。输入已知子域名列表，模型将预测可能存在的其他子域名。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("子域名发现"):
                gr.Markdown("在下方输入已知子域名（每行一个），并设置预测数量，点击执行后将显示预测结果。")
                inp = gr.Textbox(
                    label="已知子域名列表",
                    placeholder="例如：\ntest.example.com\napi.example.com\nwww.example.com",
                    lines=6,
                )
                num_pred = gr.Number(label="预测数量", value=500, minimum=1, maximum=1000, step=1)
                with gr.Row():
                    label_out = gr.Textbox(label="执行状态", interactive=False)
                    detail_out = gr.Textbox(label="预测结果说明", lines=10, interactive=False)
                run_btn = gr.Button("执行发现（演示）")
                run_btn.click(
                    fn=fake_discover,
                    inputs=[inp, num_pred],
                    outputs=[label_out, detail_out],
                )

        gr.Markdown(
            "---\n*说明：当前为轻量级演示界面，未实际下载与加载 Subwiz 模型参数。*"
        )

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=7860, share=False)


if __name__ == "__main__":
    main()
