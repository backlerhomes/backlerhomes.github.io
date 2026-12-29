const stories = document.querySelectorAll(".story");
const navigation = document.querySelector(".story-nav");
let selected = 0;

function selectStory(index) {
  selected = (index + stories.length) % stories.length;
  stories.forEach((story, i) => { story.hidden = i !== selected; });
  navigation.querySelector("span").textContent = `${selected + 1} / ${stories.length}`;
}

navigation.querySelector("button:first-child").onclick = () => selectStory(selected - 1);
navigation.querySelector("button:last-child").onclick = () => selectStory(selected + 1);
selectStory(0);
navigation.hidden = false;
