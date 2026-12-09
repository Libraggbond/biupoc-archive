---
title: 天地伟业Easy7 /Easy7/rest/file/downloadNote 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 天地伟业
product: 天地伟业
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mrS-Prjz88_W_Fua9nxI2aa_b6BbiyupP5GFJBJ--xYevTKJzkAUPrP1k_jrj4YAR0kSzLGUNL94fFKhyB1G5v7uFNNmBjN3Dmq8fHbDk64vNOmtFW_4XSY
references:
- https://mrxn.net/jswz/easy7-file-downloadNote-file-read.html
- https://cn-sec.com/archives/4701388.html
- https://www.gm7.org/archives/50414
- https://security.zone.ci/secarticles/wx/508396.html
- https://zone.ci/secarticles/wx/508396.html
- https://cn-sec.com/archives/5076954.html
- https://mrxn.net/jswz/easy7-file-uploadCheckImg-rce.html
---

# 天地伟业Easy7 /Easy7/rest/file/downloadNote 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mrS-Prjz88_W_Fua9nxI2aa_b6BbiyupP5GFJBJ--xYevTKJzkAUPrP1k_jrj4YAR0kSzLGUNL94fFKhyB1G5v7uFNNmBjN3Dmq8fHbDk64vNOmtFW_4XSY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：天地伟业
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7是一款广泛应用于安防监控领域的产品。该漏洞存在于/Easy7/rest/file/downloadNote路径中，攻击者通过构造恶意路径参数（如/../../../../../../../../proc/cpuinfo）可读取服务器上的任意文件，可能导致敏感信息泄露（如系统配置文件、用户凭证等）。由于天地伟业产品多用于关键基础设施领域，若存在公网暴露实例，可能带来严重的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-file-downloadNote-file-read.html
- https://cn-sec.com/archives/4701388.html
- https://www.gm7.org/archives/50414
- https://security.zone.ci/secarticles/wx/508396.html
- https://zone.ci/secarticles/wx/508396.html
- https://cn-sec.com/archives/5076954.html
- https://mrxn.net/jswz/easy7-file-uploadCheckImg-rce.html
