@app.route('/get_mechanics', methods=['POST'])
def get_mechanics():
    city = request.form.get('city', '').strip()
    area = request.form.get('area', '').strip()

    conn = get_db_connection()

    # 🔍 Dynamic filter logic
    query = """
        SELECT id, full_name, specialization, hourly_rate, photo_url, service_area
        FROM mechanics
        WHERE is_available = 1 AND is_approved = 1
    """
    params = []

    # agar dono fill hain → dono check karo
    if city and area:
        query += " AND (service_area LIKE ? OR service_area LIKE ?)"
        params.extend([f"%{city}%", f"%{area}%"])
    # agar sirf city hai
    elif city:
        query += " AND service_area LIKE ?"
        params.append(f"%{city}%")
    # agar sirf area hai
    elif area:
        query += " AND service_area LIKE ?"
        params.append(f"%{area}%")

    cursor = conn.execute(query, params)
    mechanics = cursor.fetchall()
    conn.close()

    mechanic_list = []
    for m in mechanics:
        mechanic_list.append({
            'id': m['id'],
            'name': m['full_name'],
            'specialization': m['specialization'],
            'hourly_rate': m['hourly_rate'] or 0,
            'rating': 4.5,  # default static rating
            'photo': m['photo_url'] or '/static/default_mechanic.jpg'
        })

    return {'mechanics': mechanic_list}