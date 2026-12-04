import math
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- ฟังก์ชันคำนวณทั้ง 18 ฟังก์ชัน (แปลงจากโค้ดเดิม) ---
def calculate_logic(func_id, inputs):
    try:
        # แปลงค่าที่รับมาทั้งหมดเป็น float
        v = {k: float(val) for k, val in inputs.items()}
    except (ValueError, TypeError):
        return {"error": "ERROR: กรุณากรอกตัวเลขให้ครบและถูกต้อง!"}

    if func_id == "1":  # พื้นที่สี่เหลี่ยมผืนผ้า
        res = v["length"] * v["width"]
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "กว้าง × ยาว"}

    elif func_id == "2":  # พื้นที่สามเหลี่ยม
        res = 0.5 * v["base"] * v["height"]
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "0.5 × ฐาน × สูง"}

    elif func_id == "3":  # พื้นที่วงกลม
        res = math.pi * (v["radius"] ** 2)
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "π × r²"}

    elif func_id == "4":  # พื้นที่สี่เหลี่ยมจัตุรัส
        res = v["side"] ** 2
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "ด้าน × ด้าน"}

    elif func_id == "5":  # พื้นที่สี่เหลี่ยมคางหมู
        res = 0.5 * (v["a"] + v["b"]) * v["height"]
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "0.5 × (ผลบวกด้านคู่ขนาน) × สูง"}

    elif func_id == "6":  # พื้นที่สี่เหลี่ยมด้านขนาน
        res = v["base"] * v["height"]
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "ฐาน × สูง"}

    elif func_id == "7":  # พื้นที่สี่เหลี่ยมขนมเปียกปูน
        res = 0.5 * v["d1"] * v["d2"]
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "0.5 × ผลคูณเส้นทแยงมุม"}

    elif func_id == "8":  # พื้นที่วงรี
        res = math.pi * v["a"] * v["b"]
        return {"result": f"{res:,.2f}", "unit": "ตารางหน่วย", "formula": "π × a × b"}

    elif func_id == "9":  # เส้นรอบวงกลม
        res = 2 * math.pi * v["radius"]
        return {"result": f"{res:,.2f}", "unit": "หน่วย", "formula": "2 × π × r"}

    elif func_id == "10":  # เส้นรอบรูปสี่เหลี่ยมผืนผ้า
        res = 2 * (v["length"] + v["width"])
        return {"result": f"{res:,.2f}", "unit": "หน่วย", "formula": "2 × (กว้าง + ยาว)"}

    elif func_id == "11":  # ปริมาตรลูกบาศก์
        res = v["side"] ** 3
        return {"result": f"{res:,.2f}", "unit": "ลูกบาศก์หน่วย", "formula": "ด้าน³"}

    elif func_id == "12":  # ปริมาตรทรงสี่เหลี่ยมมุมฉาก
        res = v["length"] * v["width"] * v["height"]
        return {"result": f"{res:,.2f}", "unit": "ลูกบาศก์หน่วย", "formula": "กว้าง × ยาว × สูง"}

    elif func_id == "13":  # ปริมาตรทรงกระบอก
        res = math.pi * (v["radius"] ** 2) * v["height"]
        return {"result": f"{res:,.2f}", "unit": "ลูกบาศก์หน่วย", "formula": "π × r² × สูง"}

    elif func_id == "14":  # ปริมาตรทรงกรวย
        res = (1 / 3) * math.pi * (v["radius"] ** 2) * v["height"]
        return {"result": f"{res:,.2f}", "unit": "ลูกบาศก์หน่วย", "formula": "(1/3) × π × r² × สูง"}

    elif func_id == "15":  # ปริมาตรทรงกลม
        res = (4 / 3) * math.pi * (v["radius"] ** 3)
        return {"result": f"{res:,.2f}", "unit": "ลูกบาศก์หน่วย", "formula": "(4/3) × π × r³"}

    elif func_id == "16":  # พีทาโกรัส
        res = math.hypot(v["a"], v["b"])
        return {"result": f"{res:,.2f}", "unit": "หน่วย", "formula": "√(a² + b²)"}

    elif func_id == "17":  # เซลเซียส เป็น ฟาเรนไฮต์
        res = (v["c"] * 9 / 5) + 32
        return {"result": f"{res:,.2f}", "unit": "°F (ฟาเรนไฮต์)", "formula": "(°C × 9/5) + 32"}

    elif func_id == "18":  # คำนวณ BMI
        if v["height_cm"] <= 0:
            return {"error": "ERROR: ส่วนสูงต้องมากกว่า 0!"}
        height_m = v["height_cm"] / 100
        res = v["weight"] / (height_m ** 2)
        status = "ผอมเกินไป" if res < 18.5 else "สมส่วน" if res < 23 else "ท้วม" if res < 25 else "อ้วน"
        return {"result": f"{res:,.2f} ({status})", "unit": "kg/m²", "formula": "น้ำหนัก / ส่วนสูง(m)²"}

    return {"error": "ไม่พบฟังก์ชันที่เลือก"}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/calculate", methods=["POST"])
def api_calculate():
    data = request.get_json()
    func_id = data.get("func_id")
    inputs = data.get("inputs", {})
    response = calculate_logic(func_id, inputs)
    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True)