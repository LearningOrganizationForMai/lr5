from matplotlib import animation, pyplot as plt
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

handler = logging.FileHandler("visualisation.log", mode="w", encoding="utf-8")
formatter = logging.Formatter("%(name)s %(asctime)s %(levelname)s %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


def visualize_sorting(sort_func, data, title="Sorting Visualization", interval=80):
    logger.info(f"Запуск визуализации: {title}, данные: {data}")
    fig, ax = plt.subplots()
    ax.set_xlim(-1, len(data))
    ax.set_ylim(0, max(data) + 5 if data else 10)

    sorted_data = None

    def update(frame):
        nonlocal sorted_data
        if frame == "finish":
            ax.clear()
            ax.bar(range(len(sorted_data)), sorted_data, color='springgreen')
            ax.set_title(f"{title} — Done! ")
            fig.canvas.manager.window.after(2500, plt.close)
            logger.info(f"Визуализация завершена: {title}")
        else:
            sorted_data = frame
            ax.clear()
            ax.bar(range(len(frame)), frame, color='steelblue')
            ax.set_title(title)
        return []

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=sort_func(data),
        repeat=False,
        blit=False,
        interval=interval,
        save_count=5
    )
    plt.show()