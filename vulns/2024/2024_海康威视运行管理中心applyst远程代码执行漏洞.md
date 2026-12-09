---
title: 海康威视运行管理中心applyST远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 海康威视
product: 海康威视运行管理中心
published: '2024-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3lRawl4-1rQfhpaIvILInc4koLGw1qqGXaMysCGSWzvnOy8S8edlAq1DKbrN06lEMy2uARZ0Zn32Bt1usZX-pQovjhHhOFrZ0oY7AVkh7PK9cJXC9HcGhA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E8%BF%90%E8%A1%8C%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83applyST%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-33936).md
- https://ddpoc.com/DVB-2024-8590.html
- https://cn-sec.com/archives/3526627.html
- https://blog.csdn.net/qq_40550150/article/details/137118692
- https://www.secevery.com/toBugInfo?id=1869305324051939329
- http://download.csdn.net/blog/column/12845133/144139154
---

# 海康威视运行管理中心applyST远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3lRawl4-1rQfhpaIvILInc4koLGw1qqGXaMysCGSWzvnOy8S8edlAq1DKbrN06lEMy2uARZ0Zn32Bt1usZX-pQovjhHhOFrZ0oY7AVkh7PK9cJXC9HcGhA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：海康威视运行管理中心
- **收录日期**：2024-12-14
- **PoC 状态**：Not yet public

## 描述

海康威视运行管理中心系统使用低版本的fastjson，攻击者可在未鉴权情况下获取服务器权限，且由于存在相关依赖，即使服务器不出网无法远程加载恶意类也可通过本地链直接命令执行，从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E8%BF%90%E8%A1%8C%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83applyST%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-33936).md
- https://ddpoc.com/DVB-2024-8590.html
- https://cn-sec.com/archives/3526627.html
- https://blog.csdn.net/qq_40550150/article/details/137118692
- https://www.secevery.com/toBugInfo?id=1869305324051939329
- http://download.csdn.net/blog/column/12845133/144139154
