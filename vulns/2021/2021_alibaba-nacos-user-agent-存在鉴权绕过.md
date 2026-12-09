---
title: Alibaba Nacos User-Agent 存在鉴权绕过
cve: ''
severity: 高危
type: 鉴权绕过
vendor: alibaba
product: Alibaba Nacos
published: '2021-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8I4WEoVwuIMA2VSwj-KhfL315Kh4xN1I_i_ABJZOnRh-PoORguDGDB9NOTTlPcrr2zWj-A1Eip4qqaD8j_6Fa2x85lHK7g
references:
- https://github.com/alibaba/nacos/issues/4701
- https://www.ksyun.com/cms/notice/192.html
- https://www.cnblogs.com/Hi-blog/p/nacos-authentication-bypass.html
- https://nacos.io/blog/faq/nacos-user-question-history15641/
- https://nacos.io/en/docs/v3.0/guide/user/auth/
- https://www.tenable.com/plugins/nessus/154416
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://cloud.tencent.com/developer/article/2258427
- https://nacos.io/en-us/docs/auth.html
- https://www.secevery.com/toAticleInfo?id=b04314aeebbf97d4b2da5095e4de48a0
- https://www.sentinelone.com/vulnerability-database/cve-2021-29441/
- https://github.com/chaitin/xray/blob/master/pocs/alibaba-nacos-v1-auth-bypass.yml
- https://www.gksec.com/nacos_unauthorized.html
- https://www.v2ex.com/t/744865
---

# Alibaba Nacos User-Agent 存在鉴权绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8I4WEoVwuIMA2VSwj-KhfL315Kh4xN1I_i_ABJZOnRh-PoORguDGDB9NOTTlPcrr2zWj-A1Eip4qqaD8j_6Fa2x85lHK7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Alibaba Nacos
- **收录日期**：2021-04-28
- **PoC 状态**：Not yet public

## 描述

Nacos 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。Nacos 提供多种鉴权方式，使用配置文件缺省参数 Nacos-Server 可未授权登陆到 Nacos 应用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/alibaba/nacos/issues/4701
- https://www.ksyun.com/cms/notice/192.html
- https://www.cnblogs.com/Hi-blog/p/nacos-authentication-bypass.html
- https://nacos.io/blog/faq/nacos-user-question-history15641/
- https://nacos.io/en/docs/v3.0/guide/user/auth/
- https://www.tenable.com/plugins/nessus/154416
- https://nvd.nist.gov/vuln/detail/CVE-2021-29441
- https://cloud.tencent.com/developer/article/2258427
- https://nacos.io/en-us/docs/auth.html
- https://www.secevery.com/toAticleInfo?id=b04314aeebbf97d4b2da5095e4de48a0
- https://www.sentinelone.com/vulnerability-database/cve-2021-29441/
- https://github.com/chaitin/xray/blob/master/pocs/alibaba-nacos-v1-auth-bypass.yml
- https://www.gksec.com/nacos_unauthorized.html
- https://www.v2ex.com/t/744865
