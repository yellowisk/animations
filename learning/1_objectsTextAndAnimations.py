from manim import *

class FirstScene(Scene):
    def construct(self):
        c = Circle()
        c.set_fill(BLUE, opacity=0.5)
        c_label = Text("My 1st Circle", font_size=24).next_to(c, DOWN)
        self.play(Create(c), Write(c_label)) # Adds with animation
        # self.add() adds without animation

        self.wait() # Deafaults to 1 sec

        s = Square().rotate(PI / 4).set_fill(PINK, opacity=0.5)
        s_label = Text("My 1st Square", font_size=24).next_to(s, DOWN)

        self.play(ReplacementTransform(c, s), ReplacementTransform(c_label, s_label))

        self.wait()

        self.play(FadeOut(s), FadeOut(s_label))

        t = Triangle()
        t.set_fill(GREEN, opacity=0.5)
        t_label = Text("My 1st Triangle", font_size=24).next_to(t, DOWN)

        self.play(FadeIn(t), Write(t_label))
        self.wait()

        finalText = Text("That's it :)", color=YELLOW, font_size=36).next_to(t, 2 * UP)
        self.play(Write(finalText))
        self.wait()

        self.play(FadeOut(t), FadeOut(t_label), FadeOut(finalText))
        self.wait()