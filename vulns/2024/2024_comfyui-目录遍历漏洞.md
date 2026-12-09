---
title: ComfyUI 目录遍历漏洞
cve: ''
severity: 中危
type: 目录遍历,任意文件读取
vendor: ''
product: ComfyUI
published: '2024-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zZyzVjS-o3Wg9D8w7cY9TkMP_wQKITwrzlE4gvYCro4Kl6s3gWw9mRNN-ZbMurk_RlyG
references:
- https://www.ddpoc.com/DVB-2024-6300.html
---

# ComfyUI 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zZyzVjS-o3Wg9D8w7cY9TkMP_wQKITwrzlE4gvYCro4Kl6s3gWw9mRNN-ZbMurk_RlyG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历,任意文件读取
- **影响产品**：ComfyUI
- **收录日期**：2024-02-28
- **PoC 状态**：Not yet public

## 描述

ComfyUI是一个开源的StableDiffusion界面webUI，它是一个强大且模块化的图形用户界面工具，用于创建和执行稳定扩散AI艺术生成的工作流程。ComfyUI存在目录遍历漏洞，未授权的攻击者可以利用此漏洞读取系统内部敏感文件导致信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6300.html
