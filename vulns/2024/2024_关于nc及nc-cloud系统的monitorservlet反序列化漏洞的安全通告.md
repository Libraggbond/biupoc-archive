---
title: 关于NC及NC Cloud系统的MonitorServlet反序列化漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qj1fcNINKIbnWJu5iNg0ybXl9DDS_EVHKYR_wyWrcDcGrhCHi2T2j0J5w1OHr2r5mj3eXIU1p88icahIB6lNL2pHZ6Mcy0GVxFVXFJnwhgks-DVoDEYr6qd5dg8fLjadGLqPq4ff
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%20U8%20cloud%20MonitorServlet%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/tool/detail/1279
- https://zone.ci/aliyun/ali_nonvd/252302.html
- https://zhzhdoai.github.io/2020/09/17/%E6%9F%90NC-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%9B%9E%E6%98%BE%E6%9E%84%E9%80%A0/
- https://cn-sec.com/archives/3004152.html
- https://github.com/qi4L/yongyouScan-go
- https://lfysec.top/2021/09/10/%E7%94%A8%E5%8F%8BNC%E6%8C%96%E6%8E%98%E7%AC%94%E8%AE%B0/
---

# 关于NC及NC Cloud系统的MonitorServlet反序列化漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qj1fcNINKIbnWJu5iNg0ybXl9DDS_EVHKYR_wyWrcDcGrhCHi2T2j0J5w1OHr2r5mj3eXIU1p88icahIB6lNL2pHZ6Mcy0GVxFVXFJnwhgks-DVoDEYr6qd5dg8fLjadGLqPq4ff) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

<span style="color: rgb(0, 0, 0);">通过MonitorServlet反序列化命令执行漏洞，可以远程执行命令，窃取服务器信息。</span>

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E7%94%A8%E5%8F%8B%20U8%20cloud%20MonitorServlet%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/tool/detail/1279
- https://zone.ci/aliyun/ali_nonvd/252302.html
- https://zhzhdoai.github.io/2020/09/17/%E6%9F%90NC-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%9B%9E%E6%98%BE%E6%9E%84%E9%80%A0/
- https://cn-sec.com/archives/3004152.html
- https://github.com/qi4L/yongyouScan-go
- https://lfysec.top/2021/09/10/%E7%94%A8%E5%8F%8BNC%E6%8C%96%E6%8E%98%E7%AC%94%E8%AE%B0/
