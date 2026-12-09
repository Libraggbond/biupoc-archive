---
title: LiveGBS user/save 存在任意用户添加漏洞
cve: ''
severity: 高危
type: 任意用户注册
vendor: ''
product: LiveGBS
published: '2024-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3tl3XDYXMwRR6rYVDUWXK_HfQheYuX35m4LiHVeXermMcdvufyA6BgL8q7pB7P0G5El42kAYT03s6q7jKWD9W_fPXMFcJwLirjSQ
references:
- https://www.ddpoc.com/DVB-2024-6993.html
---

# LiveGBS user/save 存在任意用户添加漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3tl3XDYXMwRR6rYVDUWXK_HfQheYuX35m4LiHVeXermMcdvufyA6BgL8q7pB7P0G5El42kAYT03s6q7jKWD9W_fPXMFcJwLirjSQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意用户注册
- **影响产品**：LiveGBS
- **收录日期**：2024-04-30
- **PoC 状态**：Not yet public

## 描述

LiveGBS是安徽青杮信息科技有限公司研发的一款国标(GB28181)流媒体服务软件，可提供提供用户管理及Web可视化页面管理，开源的前端页面源码;提供设备状态管理，可实时查看设备是否掉线等信息等。LiveGBS user/save存在任意用户添加漏洞，未经身份验证的攻击者可利用此漏洞创建任意管理员账户，直接接管后台服务，造成信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6993.html
