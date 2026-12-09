---
title: QNAP admin shell via Bash环境变量-代码执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: QNAP admin shell
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hAkPQis1o0upJI1f2UfIdS4VpFhW037H3_PRWGaSvV2f303AoCM4PBt8jNztWqVxPKS3qGWjB-2wsF_dglEN8S_bBRaU-Zm8I-sDipE
references:
- https://www.ddpoc.com/DVB-2021-508.html
---

# QNAP admin shell via Bash环境变量-代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hAkPQis1o0upJI1f2UfIdS4VpFhW037H3_PRWGaSvV2f303AoCM4PBt8jNztWqVxPKS3qGWjB-2wsF_dglEN8S_bBRaU-Zm8I-sDipE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：QNAP admin shell
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】QNAP 【涉及版本】除TS-100，TS-101，TS-200外的所有Turbo NAS型号 【漏洞描述】此模块允许您通过Bash环境变量代码注入在QNAP设备上生成远程管理外壳程序（utelnetd）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-508.html
