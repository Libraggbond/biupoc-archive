---
title: NginxWebUI cmdOver 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Gin
published: '2023-11-16 16:43:57'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fn_VhYve03tKzq3rWmH0P0SIKVlDcf6qTvR4d09wwyc7Q7JmfUj8a0h3AspwBcQcBk7UiBlf9Tdit4CEbMnErUcF6gQFEA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/nginxWebUI-cmdOver-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/2475.html
- https://www.ddpoc.com/DVB-2025-10165.html
- https://cn-sec.com/archives/1859612.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9E%81%E8%87%B4%E6%94%BB%E9%98%B2%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-6-29-NginxWebUI%20runCmd%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20%E9%99%84%E6%A3%80%E6%B5%8BPOC.md
- https://www.h3c.com/cn/d_202309/1930895_30003_0.htm
- https://cloud.tencent.com/developer/article/2313332
- https://zhuanlan.zhihu.com/p/640514269
- https://stack.chaitin.com/techblog/detail/118
- https://developer.aliyun.com/article/1338560
- https://www.ddpoc.com/DVB-2023-4556.html
- https://s4e.io/tools/nginx-webui-remote-code-execution
---

# NginxWebUI cmdOver 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fn_VhYve03tKzq3rWmH0P0SIKVlDcf6qTvR4d09wwyc7Q7JmfUj8a0h3AspwBcQcBk7UiBlf9Tdit4CEbMnErUcF6gQFEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Gin
- **收录日期**：2023-11-16 16:43:57
- **PoC 状态**：Not yet public

## 描述

nginxWebUI 是一款 Nginx可视化配置管理工具。NginxWebUI 存在权限绕过与后台命令执行漏洞，攻击者可在无需登录的情况下绕过路由权限校验，执行任意命令，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/nginxWebUI-cmdOver-%E5%90%8E%E5%8F%B0%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.saury.net/2475.html
- https://www.ddpoc.com/DVB-2025-10165.html
- https://cn-sec.com/archives/1859612.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9E%81%E8%87%B4%E6%94%BB%E9%98%B2%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-6-29-NginxWebUI%20runCmd%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20%E9%99%84%E6%A3%80%E6%B5%8BPOC.md
- https://www.h3c.com/cn/d_202309/1930895_30003_0.htm
- https://cloud.tencent.com/developer/article/2313332
- https://zhuanlan.zhihu.com/p/640514269
- https://stack.chaitin.com/techblog/detail/118
- https://developer.aliyun.com/article/1338560
- https://www.ddpoc.com/DVB-2023-4556.html
- https://s4e.io/tools/nginx-webui-remote-code-execution
