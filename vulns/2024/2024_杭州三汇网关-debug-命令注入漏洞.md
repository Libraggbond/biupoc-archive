---
title: 杭州三汇网关 debug 命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 杭州三汇网关
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Dq55KXEy-MGJqNXbPocTyXoBqDhJ_G89djdS8tg0CqAu2_wSf9p9q2XCgrJTriHPukv8HMbPTDG3JY5XXhJikUdD7ereYw
references:
- https://github.com/zan8in/wy876-POC/blob/main/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6debug.php%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2846.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://github.com/lpyydxs/-debugrce-
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/slslslyxz/article/details/105431736
- https://github.com/eeeeeeeeee-code/POC
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://www.gm7.org/archives/44237
---

# 杭州三汇网关 debug 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dq55KXEy-MGJqNXbPocTyXoBqDhJ_G89djdS8tg0CqAu2_wSf9p9q2XCgrJTriHPukv8HMbPTDG3JY5XXhJikUdD7ereYw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：杭州三汇网关
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

杭州三汇网关存在命令注入漏洞。此漏洞是由于debug.php对于用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/wy876-POC/blob/main/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6/%E4%B8%89%E6%B1%87%E7%BD%91%E5%85%B3%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6debug.php%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2846.html
- https://blog.csdn.net/m0_50125527/article/details/146986341
- https://github.com/lpyydxs/-debugrce-
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/slslslyxz/article/details/105431736
- https://github.com/eeeeeeeeee-code/POC
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://www.gm7.org/archives/44237
