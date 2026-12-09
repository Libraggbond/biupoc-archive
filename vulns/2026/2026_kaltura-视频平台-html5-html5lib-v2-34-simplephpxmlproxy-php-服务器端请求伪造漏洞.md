---
title: Kaltura 视频平台 /html5/html5lib/v2.34/simplePhpXMLProxy.php 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: ''
product: Kaltura
published: '2026-01-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XTmEfSAR-YeUH3hZKNjix0mMzYowkem3K0LOefCEP-4vU18jaxUjQh-Pg21MLoOlFpdYPvgLhhXcozV_R62MqS-Tw10Ie1aH8ARQyexio_uZvvcDE7kPIVCHDk011bSjuIe8D4tlRRVCFLv0nEaozN173343d_E
references:
- https://www.exploit-db.com/exploits/39563
- https://github.com/kaltura/mwEmbed/blob/master/simplePhpXMLProxy.php
---

# Kaltura 视频平台 /html5/html5lib/v2.34/simplePhpXMLProxy.php 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XTmEfSAR-YeUH3hZKNjix0mMzYowkem3K0LOefCEP-4vU18jaxUjQh-Pg21MLoOlFpdYPvgLhhXcozV_R62MqS-Tw10Ie1aH8ARQyexio_uZvvcDE7kPIVCHDk011bSjuIe8D4tlRRVCFLv0nEaozN173343d_E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：Kaltura
- **收录日期**：2026-01-30
- **PoC 状态**：Not yet public

## 描述

"DKaltura视频平台是一款广泛使用的企业级视频解决方案，其/html5/html5lib/v2.34/simplePhpXMLProxy.php接口存在**无回显服务器端请求伪造（SSRF）**漏洞。该接口作为代理功能组件，未对用户可控的url参数进行协议/目标过滤，攻击者可构造包含file:///（本地文件）、http://（内网服务）等协议的恶意请求，但漏洞无直接响应回显，需通过DNSLog、时间延迟等间接方式验证利用结果。漏洞无需身份验证，攻击复杂度低。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/39563
- https://github.com/kaltura/mwEmbed/blob/master/simplePhpXMLProxy.php
