---
title: MeterSphere 插件接口未授权访问及远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: metersphere
product: MeterSphere
published: '2025-07-22 17:02:08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7b-BUpy1bE8gcIuLNpD1xL_Tk81yk3qJU_8VzufFZ3rehgoxiwvzKo3IsH15EWHisPxOtak8m1CHrffO1AolQh5p7XlJ7P1-dYIzEdvVtBmfYpC4v7F8ky6yrh3T
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/MeterSphere-%E6%8F%92%E4%BB%B6%E6%8E%A5%E5%8F%A3%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E5%8F%8A%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
- https://blog.fit2cloud.com/?p=3193
- https://y4er.com/posts/metersphere-plugincontroller-pre-auth-rce/
- https://blog.nsfocus.net/metersphere-1/
- https://avd.aliyun.com/detail?id=AVD-2022-953356
- https://github.com/emadshanab/goby-poc6/blob/master/MeterSphere-Remote-Code-Execution.json
- https://blog.csdn.net/include_voidmain/article/details/124243870
- https://www.rksec.cn/news_detail/52.html
- http://www.infosecworld.cn/index.php?m=content&c=index&a=show&catid=38&id=498
- https://cloud.tencent.com/announce/detail/1742
- https://uzzju.com/post/32.java
- https://avd.aliyun.com/detail?id=AVD-2023-38494
---

# MeterSphere 插件接口未授权访问及远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7b-BUpy1bE8gcIuLNpD1xL_Tk81yk3qJU_8VzufFZ3rehgoxiwvzKo3IsH15EWHisPxOtak8m1CHrffO1AolQh5p7XlJ7P1-dYIzEdvVtBmfYpC4v7F8ky6yrh3T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：MeterSphere
- **收录日期**：2025-07-22 17:02:08
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/MeterSphere-%E6%8F%92%E4%BB%B6%E6%8E%A5%E5%8F%A3%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E5%8F%8A%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
- https://blog.fit2cloud.com/?p=3193
- https://y4er.com/posts/metersphere-plugincontroller-pre-auth-rce/
- https://blog.nsfocus.net/metersphere-1/
- https://avd.aliyun.com/detail?id=AVD-2022-953356
- https://github.com/emadshanab/goby-poc6/blob/master/MeterSphere-Remote-Code-Execution.json
- https://blog.csdn.net/include_voidmain/article/details/124243870
- https://www.rksec.cn/news_detail/52.html
- http://www.infosecworld.cn/index.php?m=content&c=index&a=show&catid=38&id=498
- https://cloud.tencent.com/announce/detail/1742
- https://uzzju.com/post/32.java
- https://avd.aliyun.com/detail?id=AVD-2023-38494
