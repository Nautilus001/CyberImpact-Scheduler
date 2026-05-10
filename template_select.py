from services import get_templates
def select_template():
    success = False
    # from services
    templates = get_templates()

    ids = []
    print("Templates Available")
    print("-------------------")
    for template in templates:
        print(f"Title: {template[0]}| ID: {template[1]}")
        ids.append(template[1])

    while not success:
        print("Enter ID of template to use for the mailings: ")
        id = int(input().strip())
        if id in ids: success = True

    