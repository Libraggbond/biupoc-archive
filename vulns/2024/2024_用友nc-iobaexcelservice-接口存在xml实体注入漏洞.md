---
title: 用友NC IObaExcelService 接口存在XML实体注入漏洞
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2024-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O_V_u2dl_7WI7_UjVQwQbg-P72UNWGyneHDg-GOch3NG06rSZO2F_6bZwZKofK4K5IdAhaom4vghOoE_pHEtdvpThT7YlWZcswc8KkWIvpLZNpZ-9fg
references:
- https://deded.de/archives/414183ba-3107-45b5-8b41-e637226dd75f
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6202.html
- https://cn-sec.com/archives/3587790.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/7647.html
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
---

# 用友NC IObaExcelService 接口存在XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O_V_u2dl_7WI7_UjVQwQbg-P72UNWGyneHDg-GOch3NG06rSZO2F_6bZwZKofK4K5IdAhaom4vghOoE_pHEtdvpThT7YlWZcswc8KkWIvpLZNpZ-9fg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2024-03-06
- **PoC 状态**：Not yet public

## 描述

用友NC nc.itf.bap.oba.IObaExcelService XXE漏洞，攻击者可构造恶意请求使YonYou NC 请求恶意的XML文档，从而触发XXE，从而可造成敏感信息泄漏等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://deded.de/archives/414183ba-3107-45b5-8b41-e637226dd75f
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20uapws%20wsdl%20XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6202.html
- https://cn-sec.com/archives/3587790.html
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/7647.html
- https://avd.aliyun.com/detail?id=AVD-2022-1395691
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
