---
title: 万户ezOFFICE协同管理平台 /defaultroot/platform/custom/customizecenter/js/getAutoCode.jsp;.js SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 万户
product: 万户ezOFFICE协同管理平台
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g0zQrEvGpiSSux81CwdX8OLUtq3x-G5xxr78b9TXbDNSoNcR7ED5nE-AgrEBvMF3nciHA48FHIS4XWIRFTRxhRE_VsiGxxXfeK87w-XUURKZRToAXZhyFGEXJSf30rvr3JR96iZksH3IMJzydRqEUiTK-Z2fpazl2nw2VsjSMUGp_o607p-AFQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0getAutoCode%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18749).md
- https://cloud.tencent.com/developer/article/2443508
- https://bbs.decoyit.com/thread-775-1-1.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0getAutoCode%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18749).md
- https://cn-sec.com/archives/3036783.html
- https://www.ddpoc.com/DVB-2024-7652.html
- https://www.ddpoc.com/DVB-2024-7653.html
- https://github.com/Co5mos/nuclei-tps/blob/main/README.md
---

# 万户ezOFFICE协同管理平台 /defaultroot/platform/custom/customizecenter/js/getAutoCode.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g0zQrEvGpiSSux81CwdX8OLUtq3x-G5xxr78b9TXbDNSoNcR7ED5nE-AgrEBvMF3nciHA48FHIS4XWIRFTRxhRE_VsiGxxXfeK87w-XUURKZRToAXZhyFGEXJSf30rvr3JR96iZksH3IMJzydRqEUiTK-Z2fpazl2nw2VsjSMUGp_o607p-AFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：万户ezOFFICE协同管理平台
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

万户OA ezofice是万户网络协同办公产品多年来一直将主要精力致力于中高端市场的一款OA协同办公软件产品，统一的基础管理平台,实现用户数据统一管理、权限统一分配、身份统一认证。 万户 ezOFFICE getAutoCodejsp 接口处存在SQL注入漏洞，未经身份验证的远程攻击者可利用此漏洞获取数据库权限，深入利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0getAutoCode%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18749).md
- https://cloud.tencent.com/developer/article/2443508
- https://bbs.decoyit.com/thread-775-1-1.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezOFFICE%E5%8D%8F%E5%90%8C%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0getAutoCode%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18749).md
- https://cn-sec.com/archives/3036783.html
- https://www.ddpoc.com/DVB-2024-7652.html
- https://www.ddpoc.com/DVB-2024-7653.html
- https://github.com/Co5mos/nuclei-tps/blob/main/README.md
