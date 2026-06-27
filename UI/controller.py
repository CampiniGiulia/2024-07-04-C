import flet as ft
from UI.view import View
from model.modello import Model


class Controller:
    def __init__(self, view: View, model: Model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._forma = None
        self._anno = None
        self._grafoCreato = False



    def fillDDyears(self):
        anni = self._model.getYears()
        anniOPT = list(map(lambda x: ft.dropdown.Option(data=x, text=x, on_click=self.readAnno), anni))
        self._view.ddyear.options = anniOPT

    def readAnno(self, e):
        if e.control.data is None:
            self._anno = None
        else:
            self._anno = e.control.data
        print(self._anno)

    def fillDDforme(self, e):
        forme = self._model.getShapes(self._anno)
        formeOPT = list(map(lambda x: ft.dropdown.Option(data=x, text=x, on_click=self.readForma), forme))
        self._view.ddshape.options = formeOPT
        self._view.update_page()

    def readForma(self, e):
        if e.control.data is None:
            self._forma = None
        else:
            self._forma = e.control.data
        print(self._forma)


    def handle_graph(self, e):
        if self._forma is None:
            self._view.txt_result1.controls.clear()
            self._view.txt_result1.controls.append(ft.Text("Selezionare una forma"))
            self._view.update_page()
            return
        if self._anno is None:
            self._view.txt_result1.controls.clear()
            self._view.txt_result1.controls.append(ft.Text("Selezionare una anno"))
            self._view.update_page()
            return
        self._model.buildGraph(self._forma, self._anno)
        self._grafoCreato = True
        nodi, archi = self._model.getDetails()
        self._view.txt_result1.controls.clear()
        self._view.txt_result1.controls.append(ft.Text(f"Numero di vertici: {nodi}"))
        self._view.txt_result1.controls.append(ft.Text(f"Numero di archi: {archi}"))
        top5Archi = self._model.getTop5Archi()
        self._view.txt_result1.controls.append(ft.Text(f"I 5 archi di peso maggiore sono:"))
        for n in top5Archi:
            self._view.txt_result1.controls.append(ft.Text(f"{n[0].id} -- {n[1].id} | weight= {n[2]["weight"]}"))
        self._view.update_page()

    def handle_path(self, e):
        if self._grafoCreato is False:
            self._view.txt_result2.controls.clear()
            self._view.txt_result2.controls.append(ft.Text("Creare prima il grafo"))
            self._view.update_page()
            return
        percorso, score = self._model.getBestPath()
        self._view.txt_result2.controls.clear()
        self._view.txt_result2.controls.append(ft.Text(f"Cammino migliore con score {score}"))
        for n in percorso:
            self._view.txt_result2.controls.append(ft.Text(f"{n.id}"))
        self._view.update_page()



