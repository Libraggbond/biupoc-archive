---
title: Metinfo version<=6.0.0phpinfo-信息泄露
cve: ''
severity: 低危
type: 信息泄漏
vendor: metinfo
product: MetInfo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fUI7mHUPU9EpyIIrSu6AomZZ5-92zpS5s7zFBHH3IcgAbQ6ghJrmWjjToVqHGts-_5vkXwXPaYr-vbTyC0b9IBg
references:
- https://www.ddpoc.com/DVB-2021-1271.html
---

# Metinfo version<=6.0.0phpinfo-信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fUI7mHUPU9EpyIIrSu6AomZZ5-92zpS5s7zFBHH3IcgAbQ6ghJrmWjjToVqHGts-_5vkXwXPaYr-vbTyC0b9IBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：MetInfo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Metinfo 【涉及版本】<=6.0.0 【漏洞描述】该产品存在phpinfo信息泄露漏洞，在小于该版本的metinfo里，install文件夹下有phpinfo.php文件，会泄露敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1271.html
