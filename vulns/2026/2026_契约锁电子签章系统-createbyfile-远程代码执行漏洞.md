---
title: 契约锁电子签章系统 createbyfile 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: 契约锁电子签章系统
published: '2026-07-22 18:22:42'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UjfXkOYjpkxkHfBQTXUiZVUie9kXoxRmorIv9Sqd48lhyfg1y9C0yslXqCgTg9qGQdAtes_mVvYMlwHc1QI33Qf2359Dvwa7s9BiTvE4On0eTmG3T5dNdW1_gHc
references:
- https://cn-sec.com/archives/4232871.html
- https://cn-sec.com/archives/4163839.html
- https://cn-sec.com/archives/4225088.html
- https://xz.aliyun.com/news/18245
- https://cn-sec.com/archives/4160091.html
- https://www.oscs1024.com/hd/MPS-79hi-x3ce
- https://cn-sec.com/archives/4159079.html
- https://cn-sec.com/archives/4250208.html
---

# 契约锁电子签章系统 createbyfile 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UjfXkOYjpkxkHfBQTXUiZVUie9kXoxRmorIv9Sqd48lhyfg1y9C0yslXqCgTg9qGQdAtes_mVvYMlwHc1QI33Qf2359Dvwa7s9BiTvE4On0eTmG3T5dNdW1_gHc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：契约锁电子签章系统
- **收录日期**：2026-07-22 18:22:42
- **PoC 状态**：Not yet public

## 描述

契约锁电子签章系统在 /api/document/createbyfile 接口存在文件上传导致的远程代码执行漏洞，远程攻击者可在未认证的情况下，通过上传恶意构造的文件，最终实现任意代码执行，完全控制服务器。该漏洞利用难度低，危害评级为高危（CVSS 3.1评分9.8），建议受影响的用户及时采取修复措施。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4232871.html
- https://cn-sec.com/archives/4163839.html
- https://cn-sec.com/archives/4225088.html
- https://xz.aliyun.com/news/18245
- https://cn-sec.com/archives/4160091.html
- https://www.oscs1024.com/hd/MPS-79hi-x3ce
- https://cn-sec.com/archives/4159079.html
- https://cn-sec.com/archives/4250208.html
