const mermaid = {
  initialize() {
    return undefined;
  },
  async render(id, diagram) {
    return { svg: `<svg data-id="${id}">${diagram}</svg>` };
  },
};

export default mermaid;
