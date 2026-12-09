---
title: 泛微云桥 e-Bridge checkMobile接口存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微云桥
published: '2025-05-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-kxbIl54QLl0xr7_sNN_PSoTSzlTXAe0pc9AFKYXFZyGL5ArhH0SftlMis3ITfC44oLMVBa8RS9pqeQDsw0ggvrWBGi_XLEPr1NjpMJrzlgrs7nfBSmn
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5e-Bridge%E7%B3%BB%E7%BB%9FcheckMobile%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_48539059/article/details/144603897
- https://cn-sec.com/archives/3526763.html
- https://blog.csdn.net/jjjj1029056414/article/details/134956568
- https://www.ddpoc.com/DVB-2024-5973.html
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/tag/checkmobile
---

# 泛微云桥 e-Bridge checkMobile接口存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-kxbIl54QLl0xr7_sNN_PSoTSzlTXAe0pc9AFKYXFZyGL5ArhH0SftlMis3ITfC44oLMVBa8RS9pqeQDsw0ggvrWBGi_XLEPr1NjpMJrzlgrs7nfBSmn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微云桥
- **收录日期**：2025-05-27
- **PoC 状态**：Not yet public

## 描述

泛微-云桥e-Bridge addTasteJsonp接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高 权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AE%E4%BA%91%E6%A1%A5e-Bridge%E7%B3%BB%E7%BB%9FcheckMobile%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_48539059/article/details/144603897
- https://cn-sec.com/archives/3526763.html
- https://blog.csdn.net/jjjj1029056414/article/details/134956568
- https://www.ddpoc.com/DVB-2024-5973.html
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/tag/checkmobile
