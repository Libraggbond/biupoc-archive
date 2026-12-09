---
title: 关于NC、NC Cloud、YonBIP高级版存在sql注入以及XML实体注入漏洞的修复通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC、NC Cloud、YonBIP高级版
published: '2025-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OlO9sJfZmaL_UpvLFBTKUhbBRS4DFyd-Lth5mhfWzfQAIH7Fjpz2-oXnI3ZZSvREdyMGz0auZv2L9rFGZIAg5bS7DlzI5z8DRk4TwmKRqlZFQhYkjWIxZPE5AHIWIF8Xi6CSOl4LGdy29upQXSVOmoyfbmUHfA
references:
- https://www.ufida168.com/case_detail/3470.html
- https://www.ufida168.com/case_detail/4104.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://www.ufida168.com/support/p-3510-10.html
---

# 关于NC、NC Cloud、YonBIP高级版存在sql注入以及XML实体注入漏洞的修复通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OlO9sJfZmaL_UpvLFBTKUhbBRS4DFyd-Lth5mhfWzfQAIH7Fjpz2-oXnI3ZZSvREdyMGz0auZv2L9rFGZIAg5bS7DlzI5z8DRk4TwmKRqlZFQhYkjWIxZPE5AHIWIF8Xi6CSOl4LGdy29upQXSVOmoyfbmUHfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC、NC Cloud、YonBIP高级版
- **收录日期**：2025-04-24
- **PoC 状态**：Not yet public

## 描述

NC、NC Cloud、YonBIP高级版存在可利用phoneFindPwd接口实现sql注入漏洞攻击，利用importTemplate&nbsp;接口参数XML实体注入漏洞，从而窃取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/3470.html
- https://www.ufida168.com/case_detail/4104.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-23770
- https://www.ufida168.com/support/p-3510-10.html
