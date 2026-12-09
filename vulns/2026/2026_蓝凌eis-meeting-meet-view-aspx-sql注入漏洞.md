---
title: 蓝凌EIS meeting/Meet_View.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 蓝凌
product: 蓝凌EIS
published: '2026-08-20 14:57:02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BpqbISaA_30a9eWmZuNN8e1MmCUawVjb0tP3b3jTF-gK736EDjZ1WmXT4aNma3kRFeW7kU4GBJ40wHRVtXU93sPbUDElbLr2
references:
- https://cn-sec.com/archives/3606536.html
- https://cn-sec.com/archives/2544293.html
- https://cn-sec.com/archives/2428707.html
- https://cn-sec.com/archives/2644639.html
- https://cn-sec.com/archives/2514580.html
- https://github.com/admin772/POC/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/3755420.html
- https://cn-sec.com/archives/3884017.html
- https://cn-sec.com/archives/4323467.html
- https://blog.csdn.net/nnn2188185/article/details/136441056
- https://cn-sec.com/archives/2543930.html
- https://cn-sec.com/archives/2541145.html
- https://xsx.tw/exploit/3430/
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0rpt_listreport_definefield.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zone.ci/secarticles/wx/566223.html
---

# 蓝凌EIS meeting/Meet_View.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BpqbISaA_30a9eWmZuNN8e1MmCUawVjb0tP3b3jTF-gK736EDjZ1WmXT4aNma3kRFeW7kU4GBJ40wHRVtXU93sPbUDElbLr2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：蓝凌EIS
- **收录日期**：2026-08-20 14:57:02
- **PoC 状态**：Not yet public

## 描述

蓝凌EIS系统 meeting/Meet_View.aspx 接口存在SQL注入漏洞。该接口在处理会议详情查询时，未对用户传入的参数进行安全过滤与参数化校验，攻击者可利用恶意构造的SQL语句拼接到数据库查询中，实现未授权数据读取、管理员凭证窃取或数据库写入操作，导致敏感信息泄露及系统权限被恶意接管，严重影响业务系统的机密性与完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3606536.html
- https://cn-sec.com/archives/2544293.html
- https://cn-sec.com/archives/2428707.html
- https://cn-sec.com/archives/2644639.html
- https://cn-sec.com/archives/2514580.html
- https://github.com/admin772/POC/blob/main/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0%E5%A4%9A%E4%B8%AA%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/3755420.html
- https://cn-sec.com/archives/3884017.html
- https://cn-sec.com/archives/4323467.html
- https://blog.csdn.net/nnn2188185/article/details/136441056
- https://cn-sec.com/archives/2543930.html
- https://cn-sec.com/archives/2541145.html
- https://xsx.tw/exploit/3430/
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEIS%E6%99%BA%E6%85%A7%E5%8D%8F%E5%90%8C%E5%B9%B3%E5%8F%B0rpt_listreport_definefield.aspx%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zone.ci/secarticles/wx/566223.html
