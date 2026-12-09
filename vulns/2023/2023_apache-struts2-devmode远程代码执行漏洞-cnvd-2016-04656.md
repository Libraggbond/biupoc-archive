---
title: Apache struts2 devMode远程代码执行漏洞 CNVD-2016-04656
cve: ''
severity: 严重
type: 不安全的配置
vendor: apache
product: Apache
published: '2023-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A2b31Xk7v2Ns6cN5bv_1Q5_8EIaUknOGBOXJqk4ntHb4OjI0Z_3YGSUpY2rCXQ_gxfv3MkPu4f3YWld7wAPAg2J4i_N4iQm__cZyTq1Z_4A1X6St9hBulCA
references:
- http://security.zone.ci/aliyun/ali_nonvd/265871.html
- https://www.cert.org.cn/publish/main/1/2016/20160715135900749436996/20160715135900749436996_.html
- https://ecampus.fudan.edu.cn/42/6a/c33375a410218/page.htm
- https://blog.csdn.net/chuck_kui/article/details/61413741
- https://www.tenable.com/plugins/was/112742
- https://gist.github.com/mgeeky/5ba0170a5fd0171eb91bc1fd0f2618b7
- https://www.rapid7.com/db/modules/exploit/multi/http/struts_dev_mode/
- https://github.com/fofapro/vulfocus/blob/master/images/README.md
---

# Apache struts2 devMode远程代码执行漏洞 CNVD-2016-04656

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A2b31Xk7v2Ns6cN5bv_1Q5_8EIaUknOGBOXJqk4ntHb4OjI0Z_3YGSUpY2rCXQ_gxfv3MkPu4f3YWld7wAPAg2J4i_N4iQm__cZyTq1Z_4A1X6St9hBulCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：不安全的配置
- **影响产品**：Apache
- **收录日期**：2023-06-13
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架。Apache struts2 devMode存在远程代码执行漏洞，该漏洞主要是由于发布系统时开启devMode模式导致的，即当Struts2中的devMode模式设置为true时存在远程代码执行漏洞。若WebService启动权限为最高权限时，攻击者可远程执行任意命令，包括关机、建立新用户、以及删除服务器上所有文件等其他操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://security.zone.ci/aliyun/ali_nonvd/265871.html
- https://www.cert.org.cn/publish/main/1/2016/20160715135900749436996/20160715135900749436996_.html
- https://ecampus.fudan.edu.cn/42/6a/c33375a410218/page.htm
- https://blog.csdn.net/chuck_kui/article/details/61413741
- https://www.tenable.com/plugins/was/112742
- https://gist.github.com/mgeeky/5ba0170a5fd0171eb91bc1fd0f2618b7
- https://www.rapid7.com/db/modules/exploit/multi/http/struts_dev_mode/
- https://github.com/fofapro/vulfocus/blob/master/images/README.md
