---
title: ParallelsRAS的RAS HTML5 Gateway页面-目录跳转
cve: ''
severity: 中危
type: 目录遍历
vendor: ''
product: ParallelsRAS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sPG05VdwVYJ7sfXiBq4t5CYTImPvkpLe0Z2C-Mne0McQpZt-3dfv-XwHh4ElY-eD6NV0sK531t2Dp4Ti0gZwk1TeCyUCenEzlv4aDw
references:
- https://www.ddpoc.com/DVB-2021-493.html
---

# ParallelsRAS的RAS HTML5 Gateway页面-目录跳转

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sPG05VdwVYJ7sfXiBq4t5CYTImPvkpLe0Z2C-Mne0McQpZt-3dfv-XwHh4ElY-eD6NV0sK531t2Dp4Ti0gZwk1TeCyUCenEzlv4aDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历
- **影响产品**：ParallelsRAS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Parallels远程应用程序服务器 【漏洞描述】 Parallels远程应用程序服务器的Web界面容易受到PathTraversal的攻击。在“RASHTML5Gateway”目录下请求资源时，由于文件路径验证不正确而存在漏洞。远程未经身份验证的攻击者可以利用此漏洞使用路径遍历序列（“..\\\”）从易受攻击的系统中确定任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-493.html
