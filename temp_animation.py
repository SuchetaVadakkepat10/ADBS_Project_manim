from manim import *
 
config.media_width = "75%"
config.verbosity = "WARNING"
class ShapeAndTextScene(Scene):
    def construct(self):
        text = Tex("Example Scene With Some Shapes")
 
        circle = Circle()
        circle.set_fill(BLUE, opacity=0.8)
 
        hexagon = RegularPolygon(n=6)
        hexagon.set_fill(GREEN, opacity=0.5)
 
        self.play(Write(text))
        self.play(text.animate.shift(UP*3))
        self.wait(0.3)
        self.play(DrawBorderThenFill(circle))
        self.wait()
 
        self.play(Transform(circle, hexagon), run_time=1.5)
        self.wait(0.5)
 
        self.play(hexagon.copy().animate.shift(LEFT * 3))
        self.wait(0.35)
        self.play(hexagon.copy().animate.shift(RIGHT * 3))
        self.wait()