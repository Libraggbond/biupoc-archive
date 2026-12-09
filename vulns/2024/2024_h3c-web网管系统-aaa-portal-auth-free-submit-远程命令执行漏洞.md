---
title: H3C-Web网管系统 aaa_portal_auth_free_submit 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: H3C-Web网管系统
published: '2024-12-31 17:39:19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9zJa4k0DtYGoJ7Q-mPVuNBkrX9TiQAshO__QBwWkVwhYkr4XGGlSwAvWr4tfVU5iCkH68IpkcS0LcNAqxM1_B4Gug_U-WlwE6v_hDvNG4boUxvJjjjP3S_50cMeqde7Ej9MG
references:
- https://mvip.tophant.com/detail/1900448454543544320
- https://www.secevery.com/toBugInfo?id=1868557906003935233
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%AE%89%E6%81%92-%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3-aaa_portal_auth_local_submit-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3828792.html
- https://zhiliao.h3c.com/Questions/dispcont/264630
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
---

# H3C-Web网管系统 aaa_portal_auth_free_submit 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9zJa4k0DtYGoJ7Q-mPVuNBkrX9TiQAshO__QBwWkVwhYkr4XGGlSwAvWr4tfVU5iCkH68IpkcS0LcNAqxM1_B4Gug_U-WlwE6v_hDvNG4boUxvJjjjP3S_50cMeqde7Ej9MG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：H3C-Web网管系统
- **收录日期**：2024-12-31 17:39:19
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mvip.tophant.com/detail/1900448454543544320
- https://www.secevery.com/toBugInfo?id=1868557906003935233
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E5%AE%89%E6%81%92-%E6%98%8E%E5%BE%A1%E5%AE%89%E5%85%A8%E7%BD%91%E5%85%B3-aaa_portal_auth_local_submit-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3828792.html
- https://zhiliao.h3c.com/Questions/dispcont/264630
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/README.md
