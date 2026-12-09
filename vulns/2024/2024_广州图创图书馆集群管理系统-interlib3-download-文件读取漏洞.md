---
title: 广州图创图书馆集群管理系统 /interlib3/downLoad 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 广州图创图书馆集群管理系统
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-h39novtzsIXebTmFP-ypkpsPbKdUEAoHcf2HzVGoi-2T_ptFEZogLgtLwoe8TExmcI_SWQ1rJfHMFgAd5CDK4I0URFBhHE1fRTCRK5jlZkt0JzKgoew_HqgzVS4IEQH8wtL29Qt49lc
references:
- https://blog.csdn.net/LiangYueSec/article/details/139837256
- https://www.secevery.com/toBugInfo?id=1900081988327227394
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://peiqi.wgpsec.org/wiki/webapp/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/383109.html
---

# 广州图创图书馆集群管理系统 /interlib3/downLoad 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-h39novtzsIXebTmFP-ypkpsPbKdUEAoHcf2HzVGoi-2T_ptFEZogLgtLwoe8TExmcI_SWQ1rJfHMFgAd5CDK4I0URFBhHE1fRTCRK5jlZkt0JzKgoew_HqgzVS4IEQH8wtL29Qt49lc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：广州图创图书馆集群管理系统
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

广州图创计算机软件开发有限公司是集产品研发、应用集成、客户服务为一体的高新技术企业，主要目标是为图书馆行业用户提供高质量的应用软件系统设计、集成和维护服务广州图创图书馆集群管理系统是由广州图创计算机软件开发有限公司开发的一款应用于图书馆行业的管理系统。该系统的/downLoad接口存在任意文件读取漏洞，攻击者可以通过构造精心设计的请求，读取服务器上的任意文件，可能导致敏感信息泄露、系统配置暴露等安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/LiangYueSec/article/details/139837256
- https://www.secevery.com/toBugInfo?id=1900081988327227394
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://peiqi.wgpsec.org/wiki/webapp/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6/%E5%9B%BE%E5%88%9B%E8%BD%AF%E4%BB%B6%20%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%AB%99%E7%BE%A4%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://cn-sec.com/archives/383109.html
