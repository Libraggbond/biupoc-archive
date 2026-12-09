---
title: 蓝凌EIS智慧协同平台 DingUsers.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: landray
product: 蓝凌EIS智慧协同平台
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NgxuLd9WPQsvht6guq120OC39JMBb_9Ofoe0G_3xvVaJjNy4CpMZVeluA9ArL6VSFTFF_HgFDJK9t_N22Zn1bjH1LM7OLI38QZk-5pQJub2asnKO9g
references:
- https://cn-sec.com/archives/4323467.html
- https://www.ddpoc.com/DVB-2025-9672.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/landray/landray-eis-dingusers-sqli.yaml
- https://cn-sec.com/archives/2544293.html
- https://ddpoc.com/DVB-2025-9672.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/eis
- https://www.ddpoc.com/DVB-2024-8622.html
---

# 蓝凌EIS智慧协同平台 DingUsers.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NgxuLd9WPQsvht6guq120OC39JMBb_9Ofoe0G_3xvVaJjNy4CpMZVeluA9ArL6VSFTFF_HgFDJK9t_N22Zn1bjH1LM7OLI38QZk-5pQJub2asnKO9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：蓝凌EIS智慧协同平台
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

蓝凌EIS智慧协同平台 DingUsers.aspx 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4323467.html
- https://www.ddpoc.com/DVB-2025-9672.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/landray/landray-eis-dingusers-sqli.yaml
- https://cn-sec.com/archives/2544293.html
- https://ddpoc.com/DVB-2025-9672.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/tag/eis
- https://www.ddpoc.com/DVB-2024-8622.html
