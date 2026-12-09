---
title: Sybase M-Business Anywhere agSoap.exe password Tag远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Sybase M-Business Anywhere
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sAOMdEM9oiG4lubJxlsrCdqpJ7kA81VXt5M0z9av89if7hz72mTb_RSlAuNDf-inLDXiK-QFBLJAMJwZRjaeGc6Fcya-gOYUzGLbou3ULq1AzRRhDk3ciSmEpjHMKvjUzUdDKl4
references:
- https://www.zerodayinitiative.com/advisories/ZDI-11-154/
- https://seclists.org/bugtraq/2011/May/71
- https://www.cnvd.org.cn/patchInfo/show/3813
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:SYBASE-AGSOAP-EXE-BOF.html
- https://fortiguard.fortinet.com/encyclopedia/ips/28154
- https://www.checkpoint.com/advisory/cpai-2011-381/
- https://marc.info/?l=bugtraq&m=130497388809176&w=2
---

# Sybase M-Business Anywhere agSoap.exe password Tag远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sAOMdEM9oiG4lubJxlsrCdqpJ7kA81VXt5M0z9av89if7hz72mTb_RSlAuNDf-inLDXiK-QFBLJAMJwZRjaeGc6Fcya-gOYUzGLbou3ULq1AzRRhDk3ciSmEpjHMKvjUzUdDKl4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Sybase M-Business Anywhere
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Sybase M-Business Anywhere中存在远程代码执行漏洞。该漏洞由于web服务器暴露gsoap.exe模块中的错误导致的，该模块默认监听在TCP端口8093和8094上。远程用户可以借助向web服务器发送的POST请求，发送带有无效密码标签的SOAP包，该请求能够触发此模块的缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-11-154/
- https://seclists.org/bugtraq/2011/May/71
- https://www.cnvd.org.cn/patchInfo/show/3813
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:SYBASE-AGSOAP-EXE-BOF.html
- https://fortiguard.fortinet.com/encyclopedia/ips/28154
- https://www.checkpoint.com/advisory/cpai-2011-381/
- https://marc.info/?l=bugtraq&m=130497388809176&w=2
