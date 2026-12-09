---
title: Xinference /ui 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Xinference
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8RTWKDqteI00u7UXN2o1PBkpvV3uT5u7k2KxuFtIdwU4-MXy7i4iC52C066ecBHlp8mbABV-ogBtcoDpdJQx
references:
- https://github.com/advisories/GHSA-jgxm-pq42-x2j8
- https://bbs.kanxue.com/thread-289608.htm
- https://cve.imfht.com/detail/CVE-2025-45424
- https://security.snyk.io/package/pip/xinference/1.4.1
- https://adg.csdn.net/695257a35b9f5f31781b9efa.html
- https://blog.gitcode.com/95acc455392841756f69c697d34ec2d6.html
---

# Xinference /ui 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8RTWKDqteI00u7UXN2o1PBkpvV3uT5u7k2KxuFtIdwU4-MXy7i4iC52C066ecBHlp8mbABV-ogBtcoDpdJQx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Xinference
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

Xorbits Inference（Xinference）是一个性能强大且功能全面的分布式推理框架。用于大语言模型（LLM），语音识别模型，多模态模型等各种模型的推理，可用于简化各种 AI 模型的运行和集成。若启动命令配置不当则会在公网地址造成未授权访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-jgxm-pq42-x2j8
- https://bbs.kanxue.com/thread-289608.htm
- https://cve.imfht.com/detail/CVE-2025-45424
- https://security.snyk.io/package/pip/xinference/1.4.1
- https://adg.csdn.net/695257a35b9f5f31781b9efa.html
- https://blog.gitcode.com/95acc455392841756f69c697d34ec2d6.html
