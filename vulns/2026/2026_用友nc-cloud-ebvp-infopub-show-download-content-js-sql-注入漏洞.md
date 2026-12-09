---
title: 用友NC Cloud /ebvp/infopub/show_download_content;.js SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友NC Cloud
published: '2026-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S_YHb4H79dzu7V_qPxaDmRX693q7hr3fCv_Qi9nKP9bmTdcBolAC-qqrnUJCpLFD7MqgFGntvHcfBSx6vLhYJeAdUefOMfPfJ_F8XGjI-9gOm_5Sk1NpD5xGWyim0HKb
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3128713.html
- https://cn-sec.com/archives/3135949.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8123.html
---

# 用友NC Cloud /ebvp/infopub/show_download_content;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S_YHb4H79dzu7V_qPxaDmRX693q7hr3fCv_Qi9nKP9bmTdcBolAC-qqrnUJCpLFD7MqgFGntvHcfBSx6vLhYJeAdUefOMfPfJ_F8XGjI-9gOm_5Sk1NpD5xGWyim0HKb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友NC Cloud
- **收录日期**：2026-04-14
- **PoC 状态**：Not yet public

## 描述

用友NC-Cloud是用友网络科技股份有限公司推出的面向大型企业集团的云原生ERP管理平台，基于云原生架构设计，涵盖智能财务、数字化供应链、智能制造、数字人力、协同办公等核心业务模块，支持多租户、多组织、全球化运营，广泛应用于制造、能源、建筑、金融等国民经济重点行业。用友NC-Cloud的/ebvp/infopub/show_download_content接口存在SQL时间盲注漏洞，攻击者可以通过构造恶意的id参数，利用SQL Server的WAITFOR DELAY语句进行时间延迟注入，从而逐位猜解数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3128713.html
- https://cn-sec.com/archives/3135949.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-8123.html
