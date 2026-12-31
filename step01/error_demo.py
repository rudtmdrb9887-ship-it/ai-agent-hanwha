# step01/error_demo.py
def get_last_content(conversation):
    return conversation[-1]["content"]


conversation = [{"col":"dep","col2":"dep2"}, {"col":"dep","col2":"dep2"}]
print(get_last_content(conversation))