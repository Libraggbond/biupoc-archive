---
title: 网神SecFox运维安全管理与审计系统 FastJson反序列化RCE漏洞
cve: ''
severity: 严重
type: 远程命令执行,反序列化漏洞
vendor: ''
product: 网神SecFox
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vWAiQRlOgIMDtOwPkr2pV2hDUhbfSoNrQQa57W3vlBGp1G6iU3E0t0TcY4Z0z-Qq1UE-WYmYxoBj1CZ1M0ZyyLqH98NZPVwoR_-m7eB9c5uVVgxQ3dVpu30K_TWsPutxg7PplIBZ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E7%A5%9E/%E7%BD%91%E7%A5%9ESecFox%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E4%B8%8E%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9FFastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3714177.html
- https://www.ddpoc.com/DVB-2024-8654.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%BD%91%E7%A5%9E/%E7%BD%91%E7%A5%9ESecFox%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E4%B8%8E%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9FFastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_71604403/article/details/136404241
---

# 网神SecFox运维安全管理与审计系统 FastJson反序列化RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vWAiQRlOgIMDtOwPkr2pV2hDUhbfSoNrQQa57W3vlBGp1G6iU3E0t0TcY4Z0z-Qq1UE-WYmYxoBj1CZ1M0ZyyLqH98NZPVwoR_-m7eB9c5uVVgxQ3dVpu30K_TWsPutxg7PplIBZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：网神SecFox
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

网神SecFox运维安全管理与审计系统 authService接口处使用存在漏洞 fastjson 组件，未授权的攻击者可通过fastjson序列化漏洞对系统发起攻击获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E7%A5%9E/%E7%BD%91%E7%A5%9ESecFox%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E4%B8%8E%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9FFastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3714177.html
- https://www.ddpoc.com/DVB-2024-8654.html
- https://github.com/adysec/POC/blob/main/wpoc/%E7%BD%91%E7%A5%9E/%E7%BD%91%E7%A5%9ESecFox%E8%BF%90%E7%BB%B4%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E4%B8%8E%E5%AE%A1%E8%AE%A1%E7%B3%BB%E7%BB%9FFastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_71604403/article/details/136404241
