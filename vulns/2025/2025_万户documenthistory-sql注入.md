---
title: 万户DocumentHistory sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户DocumentHistory
published: '2025-03-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/14c7OkL4pD-tdCdoDJmxxsVGz0aUKap5uPBZV2XB86vOtlf7c6Zj8g-O3E1RUkxt1HTaAcw-UpU
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentHistory.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-8978.html
- https://mrxn.net/jswz/defaultroot-ezOFFICE-DocumentHistory-sqli.html
- https://cn-sec.com/archives/4056793.html
- https://blog.csdn.net/jd_cx/article/details/148089293
- https://www.wlaqsys.com/archives/12211
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
---

# 万户DocumentHistory sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/14c7OkL4pD-tdCdoDJmxxsVGz0aUKap5uPBZV2XB86vOtlf7c6Zj8g-O3E1RUkxt1HTaAcw-UpU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户DocumentHistory
- **收录日期**：2025-03-18
- **PoC 状态**：Not yet public

## 描述

万户ezOFFICE 在 DocumentHistory 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentHistory.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2025-8978.html
- https://mrxn.net/jswz/defaultroot-ezOFFICE-DocumentHistory-sqli.html
- https://cn-sec.com/archives/4056793.html
- https://blog.csdn.net/jd_cx/article/details/148089293
- https://www.wlaqsys.com/archives/12211
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
