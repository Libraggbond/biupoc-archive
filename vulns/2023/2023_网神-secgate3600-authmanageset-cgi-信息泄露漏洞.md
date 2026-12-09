---
title: 网神 SecGate3600 authManageSet.cgi 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: 网神SecGate3600
published: '2023-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hh5_RZRWMVEIvC7YcvHoymtiwCdpjALp2OCStDv34kv6UNch_rC6Kn_nLdInKG9aKUhe_vbtD_9q4bpEUaXgUB2i-hM05AFaoxRQCo563IPr9Q
references:
- https://stack.chaitin.com/vuldb/detail/24b33afc-159b-40c0-9fa5-ed5ab8b57649
- https://github.com/luck-ying/Library-POC/blob/master/%E7%BD%91%E7%A5%9ESecGate/%E7%BD%91%E7%A5%9ESecGate3600%E9%98%B2%E7%81%AB%E5%A2%99authManageSet.cgi_%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.py
- https://blog.csdn.net/weixin_43567873/article/details/136588634
- https://blog.csdn.net/jjjj1029056414/article/details/135034932
- https://cn-sec.com/archives/2292552.html
- https://cn-sec.com/archives/2279955.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 网神 SecGate3600 authManageSet.cgi 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hh5_RZRWMVEIvC7YcvHoymtiwCdpjALp2OCStDv34kv6UNch_rC6Kn_nLdInKG9aKUhe_vbtD_9q4bpEUaXgUB2i-hM05AFaoxRQCo563IPr9Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：网神SecGate3600
- **收录日期**：2023-12-14
- **PoC 状态**：Not yet public

## 描述

网神SecGate 3600 authManageSet.cgi 接口存在敏感信息泄露漏洞，攻击者可以通过此漏洞获取控制台管理员用户名密码等凭据，可登录控制整个后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/24b33afc-159b-40c0-9fa5-ed5ab8b57649
- https://github.com/luck-ying/Library-POC/blob/master/%E7%BD%91%E7%A5%9ESecGate/%E7%BD%91%E7%A5%9ESecGate3600%E9%98%B2%E7%81%AB%E5%A2%99authManageSet.cgi_%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.py
- https://blog.csdn.net/weixin_43567873/article/details/136588634
- https://blog.csdn.net/jjjj1029056414/article/details/135034932
- https://cn-sec.com/archives/2292552.html
- https://cn-sec.com/archives/2279955.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
