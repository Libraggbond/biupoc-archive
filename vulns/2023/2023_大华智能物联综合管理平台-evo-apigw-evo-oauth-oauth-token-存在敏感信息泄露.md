---
title: 大华智能物联综合管理平台 /evo-apigw/evo-oauth/oauth/token 存在敏感信息泄露
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: 大华
product: 大华智能物联综合管理平台
published: '2023-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dMV9vVnxP_O7mQLXGdRL8PmP59AimhilGowBPvtce_UlT3RtS2auqsjfmZ5FJgMCeY9WdR-nTDXkkp-wyL8bck25S8c4jzvbIWdWS7NfL37ynw_IKQlnXhAS7ToWmcVas1_oVU8ZrQ0To6gW_rij79inaVA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0heapdump%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://blog.csdn.net/gavinxiong/article/details/149119169
- https://github.com/zan8in/pocwiki/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0justForTest%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_39573664/article/details/135225686
- https://cn-sec.com/archives/2297280.html
- https://www.cnblogs.com/priv/p/19296980
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0justForTest%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E.md
- https://open-icc.dahuatech.com/iccdoc/enterprisebase/5.0.8/wiki/evo-oauth/userPass.html
- https://mvip.tophant.com/detail/1892396426588196864
- https://www.gm7.org/archives/38310
---

# 大华智能物联综合管理平台 /evo-apigw/evo-oauth/oauth/token 存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dMV9vVnxP_O7mQLXGdRL8PmP59AimhilGowBPvtce_UlT3RtS2auqsjfmZ5FJgMCeY9WdR-nTDXkkp-wyL8bck25S8c4jzvbIWdWS7NfL37ynw_IKQlnXhAS7ToWmcVas1_oVU8ZrQ0To6gW_rij79inaVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：大华智能物联综合管理平台
- **收录日期**：2023-10-27
- **PoC 状态**：Not yet public

## 描述

浙江大华技术股份有限公司智能物联综合管理平台 /evo-apigw//evo-oauth/oauth/token 逻辑漏洞，攻击者可以登录后台

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0heapdump%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
- https://blog.csdn.net/gavinxiong/article/details/149119169
- https://github.com/zan8in/pocwiki/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0justForTest%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_39573664/article/details/135225686
- https://cn-sec.com/archives/2297280.html
- https://www.cnblogs.com/priv/p/19296980
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EICC%E6%99%BA%E8%83%BD%E7%89%A9%E8%81%94%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0justForTest%E7%94%A8%E6%88%B7%E7%99%BB%E5%BD%95%E6%BC%8F%E6%B4%9E.md
- https://open-icc.dahuatech.com/iccdoc/enterprisebase/5.0.8/wiki/evo-oauth/userPass.html
- https://mvip.tophant.com/detail/1892396426588196864
- https://www.gm7.org/archives/38310
