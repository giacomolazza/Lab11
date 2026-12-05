from model.model import Model
from UI.view import View
from UI.controller import Controller
from database.dao import DAO


model = Model()
model.build_graph(1960)
print(model.get_edges())
