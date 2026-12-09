---
title: 东胜物流软件 GetAddBillList SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2026-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IyoCqRr_dWKhb3kIYR0cWZpLYElLmcQ8huZQDwcyJCfKjXizwzFbSR-eJus0zsQB3DpFe1jSHQhea9KslystO4Ao-P1jmKFier4920I
references:
- https://www.ddpoc.com/DVB-2026-10912.html
- https://cn-sec.com/archives/2518629.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetProParentModuTreeList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://starmap.dbappsecurity.com.cn/info/7130
- https://avd.aliyun.com/detail?id=AVD-2024-1757911
- https://cn-sec.com/archives/3423519.html
- https://blog.csdn.net/jjjj1029056414/article/details/136256614
---

# 东胜物流软件 GetAddBillList SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IyoCqRr_dWKhb3kIYR0cWZpLYElLmcQ8huZQDwcyJCfKjXizwzFbSR-eJus0zsQB3DpFe1jSHQhea9KslystO4Ao-P1jmKFier4920I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2026-03-04
- **PoC 状态**：Not yet public

## 描述

东胜物流信息管理系统 GetAddBillList 接口存在sql注入漏洞，未经身份验证的远程攻击者除了可以利用SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10912.html
- https://cn-sec.com/archives/2518629.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetProParentModuTreeList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://itec.tsyzh.edu.cn/info/1005/1100.htm
- https://www.secevery.com/toBugInfo?id=1856621757140353025
- https://starmap.dbappsecurity.com.cn/info/7130
- https://avd.aliyun.com/detail?id=AVD-2024-1757911
- https://cn-sec.com/archives/3423519.html
- https://blog.csdn.net/jjjj1029056414/article/details/136256614
