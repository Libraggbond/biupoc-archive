---
title: 微软Internet Explorer 8 IESHIMS.DLL库不安全加载漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: microsoft
product: Microsoft Internet Explorer 8
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FF8PRSoGs25MDjIluyllLAIxrWWNkYXzPj39FNIw0HO1OOtaTGpOpdc1QMZjXbavBne44-_TPooaGpQXQejh4uQpb-uCb69d8FHkBh3FaGJwO0olA5iOtA
references: []
---

# 微软Internet Explorer 8 IESHIMS.DLL库不安全加载漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FF8PRSoGs25MDjIluyllLAIxrWWNkYXzPj39FNIw0HO1OOtaTGpOpdc1QMZjXbavBne44-_TPooaGpQXQejh4uQpb-uCb69d8FHkBh3FaGJwO0olA5iOtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Microsoft Internet Explorer 8
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer 8存在非可信搜索路径漏洞。此漏洞允许本地用户通过对当前工作目录植入特洛伊木马IEShims.dll来获取权限，如包含HTML文件的Desktop目录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
