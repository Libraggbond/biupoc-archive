---
title: 用友 NC /nc.pubitf.rbac.IUserPubServiceWS 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/st-isk6zk6y_KGXNs8u8L1CcFHL7By9LYPw62_pcExskv5jjd2GruOJQebtDzCUKgYFKNO-xBWtktPNdkgZaKVZobXxPu9x21jkWav6zvCh9pb_eZfnVH_8
references:
- https://cn-sec.com/archives/3587790.html
- https://deded.de/archives/88fb8377-2bc2-40c0-b818-7ce228bf040c
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pa0fu/p/18269348
- https://cn-sec.com/archives/2300935.html
- https://zone.huoxian.cn/d/201-ncxxe
---

# 用友 NC /nc.pubitf.rbac.IUserPubServiceWS 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/st-isk6zk6y_KGXNs8u8L1CcFHL7By9LYPw62_pcExskv5jjd2GruOJQebtDzCUKgYFKNO-xBWtktPNdkgZaKVZobXxPu9x21jkWav6zvCh9pb_eZfnVH_8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。&nbsp;用友 NC /nc.pubitf.rbac.IUserPubServiceWS 接口存在XML实体注入漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3587790.html
- https://deded.de/archives/88fb8377-2bc2-40c0-b818-7ce228bf040c
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pa0fu/p/18269348
- https://cn-sec.com/archives/2300935.html
- https://zone.huoxian.cn/d/201-ncxxe
