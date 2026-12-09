---
title: Openfire /sipark-log-summary.jsp 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: igniterealtime
product: Openfire
published: '2009-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/01ual7SKiwiQaJ7RQMura3asiyhio7kkdzIbTgiVpVlaesM9028iyvVuz32N5tQkf29_SjbVe6CtSz-SyLFG7u6O88rK5wPfGkot2A1rQygEMFcBC8Sk
references: []
---

# Openfire /sipark-log-summary.jsp 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/01ual7SKiwiQaJ7RQMura3asiyhio7kkdzIbTgiVpVlaesM9028iyvVuz32N5tQkf29_SjbVe6CtSz-SyLFG7u6O88rK5wPfGkot2A1rQygEMFcBC8Sk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Openfire
- **收录日期**：2009-03-24
- **PoC 状态**：Not yet public

## 描述

Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 sipark-log-summary.jsp中的type参数存在跨站脚本漏洞： String type = ParamUtils.getParameter(request, "type"); org.jivesoftware.openfire.sip.calllog.CallLogDAO的getCalls()函数处理这个用户输入(SQLCondition)并创建SQL语句： String sql = "SELECT * FROM sipPhoneLog"; sql = SQLCondition != null && !SQLCondition.equals("") ? sql + " WHERE " + SQLCondition : sql; sql += " ORDER BY datetime DESC"; 在411行CallLogDAO的createScrollablePreparedStatement()方式执行这个语句： return con.prepareStatement(sql); 由于在传送给语句对象之前动态的连接了字符串SQL，这可能导致SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
