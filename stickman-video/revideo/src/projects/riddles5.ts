import {makeProject} from '@revideo/core';
import scene from '../scenes/riddles5?scene';
export default makeProject({scenes: [scene], settings: {shared: {size: {x: 1080, y: 1920}, background: '#20242e'}, rendering: {fps: 60} as any}});
