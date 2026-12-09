---
title: 用友NC workflowService接口 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-05-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zESC301m02bxTSLT30VcE5OvTRIIRHS3hKqF3pSpxI0xtreb2Dt09NDMoxwF03klDWSf-p1KndBZ0hKpMXZSvVdnYQwEO73Ojg
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-workflowImageServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://gitee.com/hxyue/POC1
- https://www.aqtd.com/nd.jsp?id=5232
- https://cloud.tencent.com/developer/article/2443510
- https://cn-sec.com/archives/3441973.html
- https://mrxn.net/jswz/yonyou-ncc-uap-pub-fs-console-FsConsoleService-confData-sqli.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-workflowImageServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3419532.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
---

# 用友NC workflowService接口 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zESC301m02bxTSLT30VcE5OvTRIIRHS3hKqF3pSpxI0xtreb2Dt09NDMoxwF03klDWSf-p1KndBZ0hKpMXZSvVdnYQwEO73Ojg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-05-07
- **PoC 状态**：Not yet public

## 描述

用友NC系统workflowService接口的sql注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-workflowImageServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9Fshow_download_content%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/144143635
- https://gitee.com/hxyue/POC1
- https://www.aqtd.com/nd.jsp?id=5232
- https://cloud.tencent.com/developer/article/2443510
- https://cn-sec.com/archives/3441973.html
- https://mrxn.net/jswz/yonyou-ncc-uap-pub-fs-console-FsConsoleService-confData-sqli.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-workflowImageServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3419532.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-49423
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
