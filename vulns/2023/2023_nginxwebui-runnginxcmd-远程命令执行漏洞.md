---
title: NginxWebUI runNginxCmd 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Gin
published: '2023-11-16 16:30:25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RTWV3Qt4QYvbkitHuxr7WsBLaVUNsmBaXzCakPlPDd7Ds2uRurKSwk91LfKRBjVji_ktkaI7xl83Ko3FtLraC3bj6yYzH-k
references:
- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9E%81%E8%87%B4%E6%94%BB%E9%98%B2%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-6-29-NginxWebUI%20runCmd%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20%E9%99%84%E6%A3%80%E6%B5%8BPOC.md
- https://cloud.tencent.com/developer/article/2313332
- https://stack.chaitin.com/tool/detail?id=1190
- https://zhuanlan.zhihu.com/p/640514269
- https://www.h3c.com/cn/d_202309/1930895_30003_0.htm
- https://avd.aliyun.com/detail?id=AVD-2023-1672641
- http://mchz.com.cn/news/details3482
- https://zone.huoxian.cn/d/2796-nginxwebui-runcmd
- https://www.ddpoc.com/DVB-2023-5423.html
- http://nic.cqrk.edu.cn/2023_06/29_10/content-36878.html
- https://www.ctfiot.com/122889.html
- https://github.com/Lserein/NginxWebUI
- https://cloud.tencent.com/developer/article/2315015
- https://www.yooupi.site/posts/101456-19201dd4.html
- https://qkl.seebug.org/vuldb/ssvid-99708
- https://stack.chaitin.com/techblog/detail/118
- https://www.christ1na.cn/2023/07/02/nginxwebui-runcmd%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.ddpoc.com/DVB-2023-4556.html
- https://cn-sec.com/archives/1839869.html
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/nginxwebui-runcmd-remote-command-execution-vulnerability
- https://github.com/komomon/nginxWebUI_runCmd_RCE
---

# NginxWebUI runNginxCmd 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RTWV3Qt4QYvbkitHuxr7WsBLaVUNsmBaXzCakPlPDd7Ds2uRurKSwk91LfKRBjVji_ktkaI7xl83Ko3FtLraC3bj6yYzH-k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Gin
- **收录日期**：2023-11-16 16:30:25
- **PoC 状态**：Not yet public

## 描述

nginxWebUI 是一款 Nginx可视化配置管理工具。NginxWebUI 存在权限绕过与后台命令执行漏洞，攻击者可在无需登录的情况下绕过路由权限校验，执行任意命令，控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/izj007/wechat/blob/main/articles/%5B%E6%9E%81%E8%87%B4%E6%94%BB%E9%98%B2%E5%AE%9E%E9%AA%8C%E5%AE%A4%5D-2023-6-29-NginxWebUI%20runCmd%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20%E9%99%84%E6%A3%80%E6%B5%8BPOC.md
- https://cloud.tencent.com/developer/article/2313332
- https://stack.chaitin.com/tool/detail?id=1190
- https://zhuanlan.zhihu.com/p/640514269
- https://www.h3c.com/cn/d_202309/1930895_30003_0.htm
- https://avd.aliyun.com/detail?id=AVD-2023-1672641
- http://mchz.com.cn/news/details3482
- https://zone.huoxian.cn/d/2796-nginxwebui-runcmd
- https://www.ddpoc.com/DVB-2023-5423.html
- http://nic.cqrk.edu.cn/2023_06/29_10/content-36878.html
- https://www.ctfiot.com/122889.html
- https://github.com/Lserein/NginxWebUI
- https://cloud.tencent.com/developer/article/2315015
- https://www.yooupi.site/posts/101456-19201dd4.html
- https://qkl.seebug.org/vuldb/ssvid-99708
- https://stack.chaitin.com/techblog/detail/118
- https://www.christ1na.cn/2023/07/02/nginxwebui-runcmd%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.ddpoc.com/DVB-2023-4556.html
- https://cn-sec.com/archives/1839869.html
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/nginxwebui-runcmd-remote-command-execution-vulnerability
- https://github.com/komomon/nginxWebUI_runCmd_RCE
