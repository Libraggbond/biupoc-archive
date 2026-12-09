---
title: EMC Smarts Network Configuration Manager 硬编码密钥漏洞
cve: ''
severity: 中危
type: 密码学问题
vendor: ''
product: EMC Smarts Network Configuration Manager
published: '2012-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VQq4pAHElHkO3972y1Kqfkc0FMly8xFu_mqpDTIJlAu3kfD-l_7-jYYmg3bBCGnskDg03Fz-wq8iTn0VHMclc6B7LRc6mucJrOfHWjuGDaCuVPQbyEVUJMo
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-4615
- https://www.cve.org/CVERecord?id=CVE-2012-4615
- https://packetstorm.news/files/118358/EMC-Smarts-Network-Configuration-Manager-Bypass.html
- https://cve.imfht.com/detail/CVE-2012-4615
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-02254
- https://www.h3c.com/cn/d_201702/973704_30003_0.htm
- https://avd.aliyun.com/detail?id=AVD-2013-2717
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-02384
- https://www.cnvd.org.cn/patchInfo/show/36873
---

# EMC Smarts Network Configuration Manager 硬编码密钥漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VQq4pAHElHkO3972y1Kqfkc0FMly8xFu_mqpDTIJlAu3kfD-l_7-jYYmg3bBCGnskDg03Fz-wq8iTn0VHMclc6B7LRc6mucJrOfHWjuGDaCuVPQbyEVUJMo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：密码学问题
- **影响产品**：EMC Smarts Network Configuration Manager
- **收录日期**：2012-11-28
- **PoC 状态**：Not yet public

## 描述

EMC Smarts Network Configuration Manager（NCM）是美国易安信（EMC）公司的一款智能网络配置管理器。 EMC Smarts Network Configuration Manager (NCM) 9.1之前版本中存在漏洞，该漏洞源于存储凭证使用硬编码加密密钥。本地攻击者利用该漏洞用过未明向量获得敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-4615
- https://www.cve.org/CVERecord?id=CVE-2012-4615
- https://packetstorm.news/files/118358/EMC-Smarts-Network-Configuration-Manager-Bypass.html
- https://cve.imfht.com/detail/CVE-2012-4615
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-02254
- https://www.h3c.com/cn/d_201702/973704_30003_0.htm
- https://avd.aliyun.com/detail?id=AVD-2013-2717
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-02384
- https://www.cnvd.org.cn/patchInfo/show/36873
