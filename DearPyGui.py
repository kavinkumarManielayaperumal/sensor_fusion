import dearpygui.dearpygui as dpg
import math

# Simple data generation
x_data = [i for i in range(100)]
y_data = [math.sin(i * 0.1) for i in x_data]

# Callback to update the graph
def update_plot(sender, app_data):
    freq = app_data
    new_y = [math.sin(i * 0.1 * freq) for i in x_data]
    dpg.set_value("plot_data", [x_data, new_y])

dpg.create_context()

with dpg.window(label="Interactive Plot"):
    dpg.add_text("Move the slider to change the wave!")
    dpg.add_slider_float(label="Frequency", default_value=1.0, min_value=0.1, max_value=5.0,
                         callback=update_plot)

    with dpg.plot(label="Sine Wave Plot", height=400, width=600):
        dpg.add_plot_axis(dpg.mvXAxis, label="X")
        with dpg.plot_axis(dpg.mvYAxis, label="Y"):
            dpg.add_line_series(x_data, y_data, label="Sine", tag="plot_data")

dpg.create_viewport(title='DPG Example', width=700, height=500)
dpg.setup_dearpygui()
dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
