import {makeProject} from '@revideo/core';
import scene from '../scenes/duo_full4?scene';
export default makeProject({scenes: [scene], settings: {shared: {size: {x: 1080, y: 1920}, background: '#ffffff'}, rendering: {fps: 60} as any}});
