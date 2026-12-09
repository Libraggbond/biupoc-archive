---
title: 泛微-EMobile 移动管理平台 /admin/license/get 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 泛微
product: 泛微EMobile
published: '2024-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AwU3XrnLPMNEsB621ZBq7XZJj86qDaf6j8Kd8XljZoqlI9fctmYOvIbvoxdgpUtCeXaEWAfAd2OTsLZ9zrvstjeNSx-8-jQtNzFDw4c-Txad-mncf4NSVUkYB-kjlLKmn6w
references:
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B3%9B%E5%BE%AEOA-E-Mobile%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0lang2sql%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://x.threatbook.com/v5/article?threatInfoID=145263
- https://rivers.chaitin.cn/blog/cqli76h0lnec5jjug6hg
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-Mobile%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0error%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17672543.html
- http://download.csdn.net/blog/column/10118303/142339425
- https://stack.chaitin.com/vuldb/detail/eaaa91d7-759a-473c-a92e-963effe0c5af
---

# 泛微-EMobile 移动管理平台 /admin/license/get 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AwU3XrnLPMNEsB621ZBq7XZJj86qDaf6j8Kd8XljZoqlI9fctmYOvIbvoxdgpUtCeXaEWAfAd2OTsLZ9zrvstjeNSx-8-jQtNzFDw4c-Txad-mncf4NSVUkYB-kjlLKmn6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：泛微EMobile
- **收录日期**：2024-12-05
- **PoC 状态**：Not yet public

## 描述

敏感信息泄露漏洞是指由于系统或应用程序的安全措施不足，导致敏感信息（如用户数据、系统配置、内部通信等）被未授权的第三方获取。这种漏洞可能由于不当的配置、缺乏访问控制、不安全的数据处理和传输等原因造成。攻击者可能利用泄露的信息进行进一步的攻击，如身份盗窃、欺诈、数据篡改等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B3%9B%E5%BE%AEOA-E-Mobile%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0lang2sql%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://x.threatbook.com/v5/article?threatInfoID=145263
- https://rivers.chaitin.cn/blog/cqli76h0lnec5jjug6hg
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-Mobile%E7%A7%BB%E5%8A%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0error%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17672543.html
- http://download.csdn.net/blog/column/10118303/142339425
- https://stack.chaitin.com/vuldb/detail/eaaa91d7-759a-473c-a92e-963effe0c5af
