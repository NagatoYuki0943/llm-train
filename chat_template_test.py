from jinja2 import Template


chatml_template = \
    "{% for message in messages %}"\
        "{% if message['role'] == 'user' %}"\
            "{{'<|im_start|>user\n' + message['content'] + '<|im_end|>\n'}}"\
        "{% elif message['role'] == 'assistant' %}"\
            "{{'<|im_start|>assistant\n' + message['content'] + '<|im_end|>\n' }}"\
        "{% else %}"\
            "{{ '<|im_start|>system\n' + message['content'] + '<|im_end|>\n' }}"\
        "{% endif %}"\
    "{% endfor %}"\
    "{% if add_generation_prompt %}"\
        "{{ '<|im_start|>assistant\n' }}"\
    "{% endif %}"


template = Template(chatml_template)


chat_history = {
    "messages": [
        {"role": "system", "content": "你是一个助手，请回答我的问题"},
        {"role": "user", "content": "图片1:<image>, 图片2:<image>, 两张图片有什么区别"},
        {"role": "assistant", "content": "前一张是小猫，后一张是小狗"},
        {"role": "user", "content": "哪一个更可爱?"},
        {"role": "assistant", "content": "都可爱"},
    ],
    "images": ["/xxx/x.jpg", "/xxx/x.png"],
}


print(template.render(chat_history))
