---
title: 用友U8 Cloud /service/~hrpub/nc.bs.hr.tools.trans.FileServlet 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友U8 Cloud
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vlZNVRcoeSsd_BCrP2yRJesw1WLX-EpgTDeSmAfMAV8xbPG2KtiwJ6ouIKRYnkdzWNyH9AgngsJmbdua9rBEddML4jq5-b-idGlcNWs37THZXdsziAS9PxcN-mc6_6gMjFrHUHzS_KCJanM
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3FileServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2622392.html
- https://cn-sec.com/archives/2619571.html
- https://opc.csdn.net/696e00b1437a6b403369402a.html
- https://starmap.dbappsecurity.com.cn/info/6619
- https://github.com/zan8in/wy876-POC
---

# 用友U8 Cloud /service/~hrpub/nc.bs.hr.tools.trans.FileServlet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vlZNVRcoeSsd_BCrP2yRJesw1WLX-EpgTDeSmAfMAV8xbPG2KtiwJ6ouIKRYnkdzWNyH9AgngsJmbdua9rBEddML4jq5-b-idGlcNWs37THZXdsziAS9PxcN-mc6_6gMjFrHUHzS_KCJanM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是用友推出的新一代云ERP，主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案。&nbsp;用友U8 Cloud /service/~hrpub/nc.bs.hr.tools.trans.FileServlet接口处存在任意文件读取漏洞，未经身份验证的远程攻击者通过漏洞可以获取系统内部配置文件，使系统处于极不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E6%8E%A5%E5%8F%A3FileServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2622392.html
- https://cn-sec.com/archives/2619571.html
- https://opc.csdn.net/696e00b1437a6b403369402a.html
- https://starmap.dbappsecurity.com.cn/info/6619
- https://github.com/zan8in/wy876-POC
