---
title: GitBlit未授权源代码访问漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: gitblit
product: Gitblit
published: '2022-02-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UE7Tc9iXnUhlwALAyBMfJ_PNohAs7WRAKERqR2lmD0XdR0H_h63QEdGRznt_f5TDLSY4M9au5qyGi_XM_K6zeA
references:
- https://www.ddpoc.com/DVB-2022-3378.html
---

# GitBlit未授权源代码访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UE7Tc9iXnUhlwALAyBMfJ_PNohAs7WRAKERqR2lmD0XdR0H_h63QEdGRznt_f5TDLSY4M9au5qyGi_XM_K6zeA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Gitblit
- **收录日期**：2022-02-17
- **PoC 状态**：Not yet public

## 描述

GitBit是-个纯Java编写的代码管理平台,默认权限允许任意用户执行查看及下载操作,存在未授权访问漏洞，极易被黑客利用窃取存储在该平台上的系统源代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3378.html
