import {makeProject} from '@revideo/core';
import office from './scenes/office?scene';
export default makeProject({scenes: [office], settings: {shared: {size: {x: 1080, y: 1920}, background: '#20242e'}}});
