<script setup>
import LazyVideo from '../components/LazyVideo.vue';
import avatarImg from '@/assets/images/portrait.jpeg';
import bfmZeroPlaceholder from '@/assets/images/publications/bfm.mp4';
import hdmiVideo from '@/assets/images/publications/suitcase_4x.mp4';
import facetVideo from '@/assets/images/publications/facet.mp4';
import threeDgsVideo from '@/assets/images/publications/3dgs_640-fast.mp4';
import rlfpPoster from '@/assets/images/publications/rlfp.png';
import vlaPoster from '@/assets/images/projects/multi-noise.drawio.png';
import cyberDribbleVideo from '@/assets/images/projects/cyber_dribble.mp4';
import gaussFusionVideo from '@/assets/images/projects/gauss_fusion.mp4';
import audioReactiveVideo from '@/assets/images/projects/audio_reactive_controls.mp4';
import rumbaVideo from '@/assets/images/extra/rumba.mp4';
import generalHoiVideo from '@/assets/images/blog/general-hoi.mp4';
import mimicLiteVideo from '@/assets/images/projects/mimiclite-agile-demo.mp4';

const hero = {
  displayName: 'Haoyang Weng 「翁颢洋」',
  description: [
    'I\'m a final-year undergraduate at <strong>Yao Class, Tsinghua</strong>. Currently, I work with Prof. <strong>Yang Gao</strong> at IIIS and previously interned at <strong>LeCAR Lab</strong>, advised by Prof. <strong>Guanya Shi</strong>.',
    // 'I am intersted in the intersection between Machine Learning and Robotics. My goal is to build scalable and efficient robot learning algorithms.',
    // '<strong>Goal:</strong> To build scalable and efficient robot learning algorithms.',
    '<strong>Research Interests:</strong> reinforcement learning, large scale machine learning, whole-body loco-manipulation, humanoid robots.',
    'I aim to build scalable frameworks with clean engineering to <strong>unify reasoning, perception and agility</strong>. I believe that the combination of clean implementation of <strong>minimal algorithmic priors</strong> and <strong>large-scale multi-source data</strong> will lead to generalizable robot learning algorithms.'
  ],
  avatar: avatarImg,
  links: [
    {
      label: 'CV',
      icon: 'ai ai-cv',
      href: 'https://docs.google.com/document/d/17crYmr2iqoUm9oktdJ4WDM960CwqA_jkrdp36a6NkW8/edit?usp=sharing'
    },
    {
      label: 'GitHub',
      icon: 'fab fa-github',
      href: 'https://github.com/EGalahad'
    },
    {
      label: 'Google Scholar',
      icon: 'ai ai-google-scholar',
      href: 'https://scholar.google.com/citations?user=leVIam8AAAAJ&hl=en'
    },
    {
      label: 'Twitter',
      icon: 'fab fa-x-twitter',
      href: 'https://x.com/ElijahGalahad'
    }
  ]
};

const blogPosts = [
  {
    title: 'Beyond Motion Tracking: Steerable Physical Interaction Competence',
    summary: 'Dynamics-grounded controllers and expressive interfaces that realize interaction intent in the physical world.',
    date: '2026-10-18',
    month: 'Oct 2026',
    image: generalHoiVideo,
    href: '/blog/2026-10-steerable-interaction-competence/en/',
    links: [
      {
        label: 'Twitter',
        href: 'https://x.com/ElijahGalahad/status/2111872879059173632'
      }
    ]
  }
];

const entryDestination = (item, label) => item.links?.find((link) => link.label === label)?.href;

const isVideo = (path) => typeof path === 'string' && path.toLowerCase().endsWith('.mp4');

const publications = [
  // {
  //   title: 'BFM-Zero: A Promptable Behavioral Foundation Model for Humanoid Control Using Unsupervised Reinforcement Learning',
  //   authors:
  //     'Yitang Li*, Zhengyi Luo*, Tonghe Zhang$, Cunxi Dai$, Anssi Kanervisto, Andrea Tirinzoni, <strong><u>Haoyang Weng</u></strong>, Kris Kitani, Mateusz Guzek, Ahmed Touati, Alessandro Lazaric, Matteo Pirotta†, Guanya Shi†',
  //   summary:
  //       'Forward-backward model enables test-time reward optimization and natural skill interpolations.',
  //   image: bfmZeroPlaceholder,
  //   badges: ['Humanoids', 'Unsupervised RL', 'Behavioral Foundation Models'],
  //   links: [
  //     {
  //       label: 'ArXiv',
  //       href: 'https://arxiv.org/abs/2511.04131'
  //     },
  //     {
  //       label: 'Twitter',
  //       href: 'https://x.com/li_yitang/status/1986819109959712815'
  //     },
  //     {
  //       label: 'Website',
  //       href: 'https://lecar-lab.github.io/BFM-Zero/'
  //     },
  //     {
  //       label: 'Video',
  //       href: 'https://www.youtube.com/watch?v=jYI-LZNvUY4'
  //     },
  //   ]
  // },
  {
    title: 'HDMI: Learning Interactive Humanoid Whole-Body Control from Human Videos',
    authors: '<strong><u>Haoyang Weng</u></strong>, Yitang Li, Nikhil Sobanbabu, Zihan Wang, Zhengyi Luo, Tairan He, Deva Ramanan, Guanya Shi',
    summary:
      'Robot-object co-tracking enables acquiring diverse whole-body interactive humanoid skills directly from human videos.',
    image: hdmiVideo,
    badges: ['Humanoids', 'Learning from Demonstrations', 'Reinforcement Learning'],
    links: [
      {
        label: 'Website',
        href: 'https://hdmi-humanoid.github.io/'
      },
      {
        label: 'ArXiv',
        href: 'https://arxiv.org/abs/2509.16757'
      },
      {
        label: 'Twitter',
        href: 'https://x.com/ElijahGalahad/status/1970187645948174842'
      }
    ]
  },
  {
    title: 'FACET: Force-Adaptive Control via Impedance Reference Tracking for Legged Robots',
    authors: 'Botian Xu*, <strong><u>Haoyang Weng</u></strong>*, Qingzhou Lu*, Yang Gao, Huazhe Xu',
    summary:
      'Impedance reference tracking enables variable impedance control.',
    image: facetVideo,
    badges: ['CoRL 2025 (Oral)', 'Impedance Control', 'Reinforcement Learning'],
    links: [
      {
        label: 'ArXiv',
        href: 'https://arxiv.org/abs/2505.06883'
      },
      {
        label: 'Twitter',
        href: 'https://x.com/ElijahGalahad/status/1924465106655584749'
      },
      {
        label: 'Website',
        href: 'https://facet.pages.dev/'
      },
      {
        label: 'Live Demo',
        href: 'https://facet.pages.dev/#/demo'
      }
    ]
  },
  {
    title: 'On Scaling Up 3D Gaussian Splatting',
    authors: 'Hexu Zhao, <strong><u>Haoyang Weng</u></strong>*, Daohan Lu*, Ang Li, Jinyang Li, Aurojit Panda, Saining Xie',
    summary:
      '√batch-size learning-rate scaling enables near-linear speedup in distributed 3DGS training.',
    image: threeDgsVideo,
    badges: ['ICLR 2025 (Oral)', 'Optimization', 'Distributed Training'],
    links: [
      {
        label: 'ArXiv',
        href: 'https://arxiv.org/abs/2406.18533'
      },
      {
        label: 'Twitter',
        href: 'https://x.com/sainingxie/status/1806364570887569532'
      },
      {
        label: 'Website',
        href: 'https://daohanlu.github.io/scaling-up-3dgs/'
      }
    ]
  },
  {
    title: 'Reinforcement Learning with Foundation Priors: Let Embodied Agent Efficiently Learn on Its Own',
    authors: 'Weirui Ye, Yunsheng Zhang, <strong><u>Haoyang Weng</u></strong>, Xianfan Gu, Shengjie Wang, Tong Zhang, Mengchen Wang, Pieter Abbeel, Yang Gao',
    summary:
      'Policy and value foundation model guidance enables efficient real-world RL.',
    image: rlfpPoster,
    badges: ['CoRL 2024 (Oral)', 'Reinforcement Learning', 'Foundation Models'],
    links: [
      {
        label: 'ArXiv',
        href: 'https://arxiv.org/abs/2310.02635'
      },
      {
        label: 'Website',
        href: 'https://yewr.github.io/rlfp/'
      }
    ]
  }
];

const projects = [
  {
    title: 'MimicLite: Efficient & Effective General Humanoid Motion Tracking',
    summary:
      'System-level optimization enables training deployable general humanoid motion trackers in 3 hours on 8 RTX 4090 GPUs, supporting low-latency Pico teleoperation and dynamic agility.',
    image: mimicLiteVideo,
    badges: ['Humanoid Tracking', 'Sim2Real', 'System Optimization', 'Open Source'],
    links: [
      {
        label: 'Code',
        href: 'https://github.com/EGalahad/mimic-lite'
      }
    ]
  },
  {
    title: 'VLA-Scratch',
    summary:
      'A flow VLA from scratch, with system-level and optimization-level acceleration techniques.',
    image: vlaPoster,
    badges: ['Vision-Language-Action Models', 'Robotics'],
    links: [
      {
        label: 'Code',
        href: 'https://github.com/EGalahad/vla-scratch'
      },
      {
        label: 'Twitter (co-training)',
        href: 'https://x.com/ElijahGalahad/status/2007091648619217301'
      },
      {
        label: 'Twitter (infra)',
        href: 'https://x.com/ElijahGalahad/status/2013644966854357173'
      }
    ]
  },
  // {
  //   title: 'Accelerating Model-based Learning of Locomotion with Pretrained Demonstrations',
  //   summary:
  //     'PPO-trained A1 robot locomotion in IsaacGym with Dreamer-based online fine-tuning in MuJoCo.',
  //   image: '/images/projects/gym2mjc.png',
  //   badges: ['Model-based RL', 'Robotics']
  // },
  {
    title: 'Cyber Dribble: Flexible Framework for Agile Dribbling with Cyberdog2',
    summary:
      'A full-stack deployment pipeline for agile dribbling on Cyberdog2 with pybind11.',
    image: cyberDribbleVideo,
    badges: ['Reinforcement Learning', 'C++/Pybind11', 'Sim2Real', 'Robotics'],
    links: [
      {
        label: 'Code',
        href: 'https://github.com/EGalahad/dribbling_cyberdog2'
      }
    ]
  },
  {
    title: 'Gauss Fusion: Seamless 3D Object Integration using Gaussian Splatting',
    summary:
      'Gaussian Splatting preprocessing and merging pipeline with interactive 3D visualization tools.',
    image: gaussFusionVideo,
    badges: ['Gaussian Splatting', '3D Reconstruction'],
    links: [
      {
        label: 'Code',
        href: 'https://github.com/EGalahad/GaussFusion'
      }
    ]
  },
  {
    title: 'Audio Reactive Controls: Real Time Visualization of Music on Customised Hardware',
    summary:
      'Custom music player driving ferrofluids and LED strips with low-latency audio processing in C++/libpulse.',
    image: audioReactiveVideo,
    badges: ['Embedded Systems', 'C++/libpulse', 'Raspberry Pi'],
    links: [
      {
        label: 'Code',
        href: 'https://github.com/EGalahad/AudioReactiveControls'
      }
    ]
  }
];

const extracurricular = [
  {
    title: 'Tsinghua Ballroom Dance Team',
    summary: 'Majors in Latin dance.',
    image: rumbaVideo,
    links: [
      { label: 'Video', href: 'https://www.youtube.com/watch?v=rBfd060oc5k' }
    ]
  }
];
</script>

<template>
  <v-container class="page" tag="main">
    <section class="profile" aria-label="About Haoyang Weng">
      <header class="profile-heading">
        <h1 class="page-heading">
          <span class="name-english">Haoyang Weng</span>
          <span class="name-chinese" lang="zh-CN">翁颢洋</span>
        </h1>
      </header>
      <div class="bio-text">
        <p v-for="line in hero.description" :key="line" v-html="line" />
      </div>
      <aside class="bio-photo">
        <v-sheet class="portrait-frame" elevation="0">
          <v-img :src="hero.avatar" :alt="`Portrait of ${hero.displayName}`" cover class="portrait" />
        </v-sheet>
        <nav class="social-icons" aria-label="Profile links">
          <a
            v-for="link in hero.links"
            :key="link.href"
            :href="link.href"
            :title="link.label"
            :aria-label="link.label"
            target="_blank"
            rel="noopener noreferrer"
          >
            <i :class="link.icon" aria-hidden="true" />
          </a>
        </nav>
      </aside>
    </section>

    <v-row id="blog" class="section blog-section">
      <v-col cols="12">
        <h2 class="section-heading">Blog</h2>
        <v-divider class="section-divider" />
      </v-col>
      <v-col cols="12" class="entry-item" v-for="post in blogPosts" :key="post.href">
        <v-row class="entry entry-clickable publication-entry" align="start">
          <v-col cols="12" sm="4" class="entry-media">
            <v-sheet class="entry-frame" elevation="0">
              <LazyVideo
                :src="post.image"
                class="entry-video"
                autoplay
                muted
                loop
                playsinline
                preload="metadata"
              />
            </v-sheet>
          </v-col>
          <v-col cols="12" sm="8" class="entry-body">
            <h3 class="entry-title"><a :href="post.href" class="publication-main-link">{{ post.title }}</a><span class="entry-arrow" aria-hidden="true">→</span></h3>
            <p class="entry-authors"><time :datetime="post.date">{{ post.month }}</time></p>
            <p class="entry-summary">{{ post.summary }}</p>
            <div class="entry-links publication-links">
              <a v-for="link in post.links" :key="link.href" :href="link.href" target="_blank" rel="noopener noreferrer">{{ link.label }}</a>
            </div>
          </v-col>
        </v-row>
        <v-divider class="entry-divider" />
      </v-col>
    </v-row>

    <v-row class="section">
      <v-col cols="12">
        <h2 class="section-heading">Publications</h2>
        <v-divider class="section-divider" />
      </v-col>
      <v-col cols="12" class="entry-item" v-for="item in publications" :key="item.title">
        <v-row class="entry entry-clickable publication-entry" align="start">
          <v-col cols="12" sm="4" class="entry-media">
            <v-sheet class="entry-frame" elevation="0">
              <LazyVideo
                v-if="isVideo(item.image)"
                :src="item.image"
                class="entry-video"
                autoplay
                muted
                loop
                playsinline
                preload="metadata"
              />
              <v-img
                v-else
                :src="item.image"
                :alt="`${item.title} preview`"
                cover
                class="entry-image"
              />
            </v-sheet>
          </v-col>
          <v-col cols="12" sm="8" class="entry-body">
            <h3 class="entry-title"><a :href="entryDestination(item, 'Website')" class="publication-main-link" target="_blank" rel="noopener noreferrer">{{ item.title }}</a><span class="entry-arrow" aria-hidden="true">→</span></h3>
            <p v-if="item.authors" class="entry-authors"><span v-html="item.authors" /></p>
            <p class="entry-summary">{{ item.summary }}</p>
            <div class="entry-tags">
              <span v-for="badge in item.badges" :key="badge" class="tag">{{ badge }}</span>
            </div>
            <div class="entry-links publication-links">
              <a v-for="link in item.links.filter((link) => link.label !== 'Website')" :key="link.href" :href="link.href" target="_blank" rel="noopener noreferrer">{{ link.label }}</a>
            </div>
          </v-col>
        </v-row>
        <v-divider class="entry-divider" />
      </v-col>
    </v-row>

    <v-row class="section">
      <v-col cols="12">
        <h2 class="section-heading">Project Highlights</h2>
        <v-divider class="section-divider" />
      </v-col>
      <v-col cols="12" class="entry-item" v-for="item in projects" :key="item.title">
        <v-row class="entry entry-clickable publication-entry" align="start">
          <v-col cols="12" sm="4" class="entry-media">
            <v-sheet class="entry-frame" elevation="0">
              <LazyVideo
                v-if="isVideo(item.image)"
                :src="item.image"
                class="entry-video"
                autoplay
                muted
                loop
                playsinline
                preload="metadata"
              />
              <v-img
                v-else
                :src="item.image"
                :alt="`${item.title} preview`"
                cover
                class="entry-image"
                lazy-src
              />
            </v-sheet>
          </v-col>
          <v-col cols="12" sm="8" class="entry-body">
            <h3 class="entry-title"><a :href="entryDestination(item, 'Code')" class="publication-main-link" target="_blank" rel="noopener noreferrer">{{ item.title }}</a><span class="entry-arrow" aria-hidden="true">→</span></h3>
            <p class="entry-summary">{{ item.summary }}</p>
            <div class="entry-tags">
              <span v-for="badge in item.badges" :key="badge" class="tag">{{ badge }}</span>
            </div>
            <div v-if="item.links?.filter((link) => link.label !== 'Code').length" class="entry-links publication-links">
              <a v-for="link in item.links.filter((link) => link.label !== 'Code')" :key="link.href" :href="link.href" target="_blank" rel="noopener noreferrer">{{ link.label }}</a>
            </div>
          </v-col>
        </v-row>
        <v-divider class="entry-divider" />
      </v-col>
    </v-row>

    <v-row class="section">
      <v-col cols="12">
        <h2 class="section-heading">Extracurricular</h2>
        <v-divider class="section-divider" />
      </v-col>
      <v-col cols="12" class="entry-item" v-for="item in extracurricular" :key="item.title">
        <v-row tag="a" :href="entryDestination(item, 'Video')" target="_blank" rel="noopener noreferrer" class="entry entry-clickable" align="start">
          <v-col cols="12" sm="4" class="entry-media">
            <v-sheet class="entry-frame" elevation="0">
              <LazyVideo
                v-if="isVideo(item.image)"
                :src="item.image"
                class="entry-video"
                autoplay
                muted
                loop
                playsinline
                preload="metadata"
              />
              <v-img
                v-else
                :src="item.image"
                :alt="`${item.title} preview`"
                cover
                class="entry-image"
              />
            </v-sheet>
          </v-col>
          <v-col cols="12" sm="8" class="entry-body">
            <h3 class="entry-title"><span>{{ item.title }}</span><span class="entry-arrow" aria-hidden="true">→</span></h3>
            <p class="entry-authors">{{ item.timeframe }}</p>
            <p class="entry-summary">{{ item.summary }}</p>
          </v-col>
        </v-row>
        <v-divider class="entry-divider" />
      </v-col>
    </v-row>
  </v-container>
</template>

<style scoped>
.page {
  max-width: 920px;
  margin: 40px auto 64px;
  padding: 0 24px;
  color: #242424;
  font-family: 'IBM Plex Sans', 'PingFang SC', 'Noto Sans CJK SC', 'Microsoft YaHei', sans-serif;
  font-size: 16px;
  line-height: 1.6;
}

.profile {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 160px;
  grid-template-areas: 'heading .' 'body photo';
  grid-template-rows: auto 1fr;
  gap: 12px 32px;
}

.profile-heading {
  grid-area: heading;
}

.page-heading {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 0.1em 0.4em;
  font-size: 2rem;
  font-weight: 600;
  line-height: 1.25;
  letter-spacing: -0.025em;
  margin: 0;
}

.page-heading > span {
  white-space: nowrap;
}

.name-chinese {
  color: #777;
  font-size: 0.75em;
  font-weight: 400;
  letter-spacing: 0;
}

.bio-photo {
  grid-area: photo;
  display: flex;
  flex-direction: column;
  align-items: center;
  align-self: start;
  gap: 6px;
}

.portrait-frame {
  width: 100%;
  overflow: hidden;
  border-radius: 6px;
}

.portrait {
  width: 100%;
  height: 100%;
}

.social-icons {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 0.6rem;
  width: 100%;
}

.social-icons a {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 2.4rem;
  height: 2.4rem;
  border-radius: 50%;
  color: #1772d0;
  font-size: 1.3rem;
  text-decoration: none;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.social-icons a:hover,
.social-icons a:active,
.social-icons a:focus-visible {
  color: #f09228;
  background-color: rgba(23, 114, 208, 0.08);
}

.social-icons .ai {
  font-size: 1.4rem;
}

.bio-text {
  grid-area: body;
  color: #4b4b4b;
  min-width: 0;
}

.bio-text p {
  margin: 0;
}

.bio-text p + p {
  margin-top: 10px;
}

.bio-text :deep(strong) {
  color: #242424;
  font-weight: 600;
}

.section {
  margin-top: 28px;
}

.section-heading {
  font-size: 1.3rem;
  line-height: 1.35;
  font-weight: 600;
  margin: 0 0 8px;
}

.section-divider {
  margin-bottom: 8px;
}

.entry-item {
  padding-block: 0;
}

.entry {
  margin-block: 0;
}

.entry > .entry-media,
.entry > .entry-body {
  padding-block: 8px;
}

.publication-entry {
  position: relative;
}

.publication-main-link {
  color: inherit;
}

.publication-main-link::after {
  content: '';
  position: absolute;
  inset: 0;
  z-index: 1;
  border-radius: 8px;
}

.publication-main-link:focus-visible {
  outline: none;
}

.publication-main-link:focus-visible::after {
  outline: 2px solid #1772d0;
  outline-offset: 4px;
}

.publication-links {
  position: relative;
  z-index: 2;
  pointer-events: none;
  display: flex;
  flex-wrap: wrap;
  font-size: 0.8rem;
  gap: 12px;
  font-weight: 600;
}

.publication-links a {
  pointer-events: auto;
}

.entry-clickable {
  color: #1a1a1a;
  border-radius: 8px;
  transition: background-color 160ms ease;
  text-decoration: none;
}

.entry-clickable:hover {
  background: #f5f7f3;
  color: #1a1a1a;
}

.entry-clickable:focus-visible {
  outline: 2px solid #1772d0;
  outline-offset: 4px;
}

.entry-clickable:hover .entry-title {
  color: #1772d0;
}

.entry-clickable .entry-title {
  display: flex;
  align-items: flex-start;
  gap: 18px;
}

.entry-arrow {
  flex-shrink: 0;
  margin-left: auto;
  color: #7d8975;
  font-size: 1.4rem;
  font-weight: 400;
  line-height: 1.2;
}

.entry-clickable .entry-media {
  pointer-events: none;
}

.entry-media {
  display: flex;
}

.entry-frame {
  width: 100%;
  overflow: hidden;
  border-radius: 10px;
  aspect-ratio: 16 / 9;
}

.entry-image {
  width: 100%;
  height: 100%;
}

.entry-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border: 0;
  display: block;
  background: #000;
}

.entry-placeholder {
  width: 100%;
  height: 100%;
  min-height: 200px;
  background: linear-gradient(120deg, #f2f4f7 0%, #eaedf3 50%, #f2f4f7 100%);
  background-size: 200% 100%;
  animation: placeholder-shimmer 1.2s ease-in-out infinite;
  border-radius: 10px;
}

@keyframes placeholder-shimmer {
  0% {
    background-position: 100% 0;
  }
  100% {
    background-position: -100% 0;
  }
}

.entry-image :deep(img) {
  object-fit: cover;
}

.entry-body {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.entry-title {
  margin: 0;
  font-size: 1.05rem;
  line-height: 1.4;
  font-weight: 600;
  color: #1a1a1a;
}

.entry-authors {
  margin: 0;
  color: #4a4a4a;
  font-size: 0.875rem;
  line-height: 1.5;
}

.entry-summary {
  margin: 0;
  color: #343434;
  font-size: 0.875rem;
  line-height: 1.55;
}

.entry-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.tag {
  padding: 2px 10px;
  border-radius: 12px;
  background-color: #eef4fb;
  color: #1f4f8a;
  font-size: 0.8rem;
  font-weight: 600;
}

.entry-divider {
  margin: 8px 0;
}

.blog-section {
  scroll-margin-top: 32px;
}

@media (prefers-reduced-motion: reduce) {
  .entry-clickable {
    transition: none;
  }
}

@media (max-width: 960px) {
  .page {
    margin: 32px auto 56px;
    padding: 0 20px;
  }
}

@media (max-width: 600px) {
  .page {
    margin-top: 24px;
  }

  .profile {
    grid-template-columns: minmax(0, 1fr);
    grid-template-areas: 'heading' 'body';
    gap: 12px;
  }

  .page-heading {
    font-size: clamp(1.5rem, 6.5vw, 1.75rem);
  }

  .section {
    margin-top: 24px;
  }

  .bio-photo {
    display: none;
  }

  .bio-text {
    width: 100%;
  }
}
</style>
