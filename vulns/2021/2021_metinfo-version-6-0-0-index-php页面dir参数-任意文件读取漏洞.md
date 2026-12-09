---
title: Metinfo version<=6.0.0 index.php页面dir参数-任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: metinfo
product: MetInfo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v4d_kOJ2_gf67Tj2hSG7Rio3ENtnvorsZLFOqZH5VPDQfbSPkQOjO2SJ_BMnifJxpmOK63MDPRQiZaD93OWpt3hMwITMqcFjh0WznmAwqVOApW95O7eW0OaStP_S1-JyipGl
references:
- https://www.ddpoc.com/DVB-2021-408.html
---

# Metinfo version<=6.0.0 index.php页面dir参数-任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v4d_kOJ2_gf67Tj2hSG7Rio3ENtnvorsZLFOqZH5VPDQfbSPkQOjO2SJ_BMnifJxpmOK63MDPRQiZaD93OWpt3hMwITMqcFjh0WznmAwqVOApW95O7eW0OaStP_S1-JyipGl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：MetInfo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Metinfo系统 【涉及版本】Metinfo version<=6.0.0 【漏洞描述】 Metinfo小于等于6.0.0版本/member/index.php文件dir参数存在任意文件读取漏洞，可以获取数据库配置文件，比如用户名密码等，可能会导致用户敏感数据被窃取，网站被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-408.html
