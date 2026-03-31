import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

barang_terjual = ctrl.Antecedent(np.arange(0, 101), "barang_terjual")
barang_terjual["Rendah"] = fuzz.trimf(barang_terjual.universe, [0, 0, 40])
barang_terjual["Sedang"] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual["Tinggi"] = fuzz.trimf(barang_terjual.universe, [60, 100, 100])

permintaan = ctrl.Antecedent(np.arange(0, 301), "permintaan")
permintaan["Rendah"] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan["Sedang"] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan["Tinggi"] = fuzz.trimf(permintaan.universe, [200, 300, 300])

harga_per_item = ctrl.Antecedent(np.arange(0, 11), "harga_per_item")
harga_per_item["Murah"] = fuzz.trimf(harga_per_item.universe, [0, 0, 4])
harga_per_item["Sedang"] = fuzz.trimf(harga_per_item.universe, [3, 5, 8])
harga_per_item["Mahal"] = fuzz.trimf(harga_per_item.universe, [6, 10, 10])

profit = ctrl.Antecedent(np.arange(0, 4.1, 0.1), "profit")
profit["Rendah"] = fuzz.trimf(profit.universe, [0, 0, 1])
profit["Sedang"] = fuzz.trimf(profit.universe, [1, 2, 2.5])
profit["Tinggi"] = fuzz.trapmf(profit.universe, [1.5, 2.5, 4, 4])

stok_makanan = ctrl.Consequent(np.arange(0, 11), "stok_makanan")
stok_makanan["Sedang"] = fuzz.trimf(stok_makanan.universe, [1, 5, 9])
stok_makanan["Banyak"] = fuzz.trimf(stok_makanan.universe, [6, 10, 10])

rule1 = ctrl.Rule(
    barang_terjual["Tinggi"]
    & permintaan["Tinggi"]
    & harga_per_item["Murah"]
    & profit["Tinggi"],
    stok_makanan["Banyak"],
)

rule2 = ctrl.Rule(
    barang_terjual["Tinggi"]
    & permintaan["Tinggi"]
    & harga_per_item["Murah"]
    & profit["Sedang"],
    stok_makanan["Sedang"],
)

rule3 = ctrl.Rule(
    barang_terjual["Tinggi"]
    & permintaan["Sedang"]
    & harga_per_item["Murah"]
    & profit["Sedang"],
    stok_makanan["Sedang"],
)

rule4 = ctrl.Rule(
    barang_terjual["Sedang"]
    & permintaan["Tinggi"]
    & harga_per_item["Murah"]
    & profit["Sedang"],
    stok_makanan["Sedang"],
)

rule5 = ctrl.Rule(
    barang_terjual["Sedang"]
    & permintaan["Tinggi"]
    & harga_per_item["Murah"]
    & profit["Tinggi"],
    stok_makanan["Banyak"],
)

rule6 = ctrl.Rule(
    barang_terjual["Rendah"]
    & permintaan["Rendah"]
    & harga_per_item["Sedang"]
    & profit["Sedang"],
    stok_makanan["Sedang"],
)

engine = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
system = ctrl.ControlSystemSimulation(engine)
system.input["barang_terjual"] = 80
system.input["permintaan"] = 255
system.input["harga_per_item"] = 2.5  # 25rb
system.input["profit"] = 3.5  # 3.5jt
system.compute()
print(system.output["stok_makanan"])

barang_terjual.view()
permintaan.view()
harga_per_item.view()
profit.view()
stok_makanan.view()
stok_makanan.view(sim=system)
