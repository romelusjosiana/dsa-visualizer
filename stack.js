class Stack {
  constructor() {
    this.items = [];
  }

  push(element) {
    this.items.push(element);
    this.render();
  }

  pop() {
    if (this.items.length === 0) {
      alert("Stack is empty");
      return;
    }
    this.items.pop();
    this.render();
  }

  peek() {
    alert(this.items[this.items.length - 1]);
  }

  render() {
    const display = document.getElementById("stack");
    display.innerHTML = "";

    for (let i = this.items.length - 1; i >= 0; i--) {
      const div = document.createElement("div");
      div.className = "box";
      div.textContent = this.items[i];
      display.appendChild(div);
    }
  }
}

const stack = new Stack();

function pushValue() {
  const input = document.getElementById("value");
  stack.push(input.value);
  input.value = "";
}

function popValue() {
  stack.pop();
}
