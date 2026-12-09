---
title: ONLYOFFICE Document Server 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: ONLYOFFICE
published: '2021-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H0X8_Lt0xDJdbUE95ak06x7Ke38RC7n4kX29xnc2l7lWlIoA6qrQBe_89NZ-grkaRQUNv8H3ANjkv8s5dFlTwxNmFsgfIbTjKlmmdgGU
references:
- https://stack.chaitin.com/vuldb/detail/de2e397b-b03e-42f7-a050-62a1d0423610
- https://www.lrqa.com/en/cyber-labs/exploiting-onlyoffice-web-sockets-for-unauthenticated-remote-code-execution/
- https://avd.aliyun.com/detail?id=AVD-2021-25830
- https://github.com/firsov/onlyoffice/blob/main/CVE-2023-34939-PoC.md
- https://buaq.net/go-170195.html
- https://cn-sec.com/archives/1478282.html
- https://app.opencve.io/cve/?product=document_server&vendor=onlyoffice
- https://medium.com/@mihat2/onlyoffice-document-server-path-traversal-fdd573fec291
- https://github.com/merrychap/POC-onlyoffice
- https://www.cve.org/CVERecord?id=CVE-2021-25833
---

# ONLYOFFICE Document Server 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H0X8_Lt0xDJdbUE95ak06x7Ke38RC7n4kX29xnc2l7lWlIoA6qrQBe_89NZ-grkaRQUNv8H3ANjkv8s5dFlTwxNmFsgfIbTjKlmmdgGU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：ONLYOFFICE
- **收录日期**：2021-03-02
- **PoC 状态**：Not yet public

## 描述

Ascensio System ONLYOFFICE Document Server是拉脱维亚Ascensio System公司的一套在线办公协作套件。该产品支持文本、电子表格和演示文稿的查看和编辑等。 Ascensio System ONLYOFFICE Document Server v4.0.0-9-v5.6.3 存在安全漏洞，该漏洞[core]模块中发现一个文件扩展名处理问题。远程攻击者可利用该漏洞可以获得DocumentServer上的远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/de2e397b-b03e-42f7-a050-62a1d0423610
- https://www.lrqa.com/en/cyber-labs/exploiting-onlyoffice-web-sockets-for-unauthenticated-remote-code-execution/
- https://avd.aliyun.com/detail?id=AVD-2021-25830
- https://github.com/firsov/onlyoffice/blob/main/CVE-2023-34939-PoC.md
- https://buaq.net/go-170195.html
- https://cn-sec.com/archives/1478282.html
- https://app.opencve.io/cve/?product=document_server&vendor=onlyoffice
- https://medium.com/@mihat2/onlyoffice-document-server-path-traversal-fdd573fec291
- https://github.com/merrychap/POC-onlyoffice
- https://www.cve.org/CVERecord?id=CVE-2021-25833
