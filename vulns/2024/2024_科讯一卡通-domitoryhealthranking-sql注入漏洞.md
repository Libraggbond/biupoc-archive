---
title: 科讯一卡通 domitoryHealthRanking sql注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: ''
product: 科讯一卡通
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VjVij4LqQuO5K_SGdiX5OCeMDSD8IhrXiPYRvl-d_eue3iHrprQgEgq1pkfAKhTtdXXmntvGrzdWqvqyDvoeJa3pKR7Y6yWZSjTN1C9juZU
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%AE%AF%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E4%BA%91%E5%B9%B3%E5%8F%B0/%E7%A7%91%E8%AE%AF%E4%B8%80%E5%8D%A1%E9%80%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdormitoryHealthRanking%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7590.html
- https://www.secevery.com/toBugInfo?id=1816301809032142850
- https://wiki.shikangsi.com/list/all/?page=85
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://6cloudtech.com/portal/article/index/id/1255.html
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://github.com/adminlove520/pocWiki
---

# 科讯一卡通 domitoryHealthRanking sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VjVij4LqQuO5K_SGdiX5OCeMDSD8IhrXiPYRvl-d_eue3iHrprQgEgq1pkfAKhTtdXXmntvGrzdWqvqyDvoeJa3pKR7Y6yWZSjTN1C9juZU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：科讯一卡通
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

科讯一卡通存在sql注入漏洞，该漏洞是由于domitoryHealthRanking接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%AE%AF%E5%9B%BE%E4%B9%A6%E9%A6%86%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E4%BA%91%E5%B9%B3%E5%8F%B0/%E7%A7%91%E8%AE%AF%E4%B8%80%E5%8D%A1%E9%80%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdormitoryHealthRanking%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7590.html
- https://www.secevery.com/toBugInfo?id=1816301809032142850
- https://wiki.shikangsi.com/list/all/?page=85
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://6cloudtech.com/portal/article/index/id/1255.html
- https://www.lmboke.com/archives/800-chang-yong-lou-dong-poc-exp
- https://github.com/adminlove520/pocWiki
