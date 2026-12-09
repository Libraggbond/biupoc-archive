---
title: 瑞友天翼应用虚拟化系统 /RAPAgent.XGI GETApplication SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 瑞友天翼
product: 瑞友天翼应用虚拟化系统
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F3CNE0jfOSB4mPfnz25ljV0dldTK7v4DZuI5hafxb__EYw_u0GgkH6gpgizcH_ragSbjsL1DbRPY_NWi2rmfG0jt9yzv3PuUo5UmD--fB2vlRGPcaDCFebIimk20QbXUdemZuRskYarE2Q
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-RAPAgent%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/adminlove520/pocWiki/blob/main/%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/629454176
- https://zone.huoxian.cn/d/2738
- https://www.cnblogs.com/hetianlab/p/18281128
- https://rivers.chaitin.cn/blog/cq94tvp0lnechd2449ug
- https://www.aqtd.com/nd.jsp?id=4973
- https://blog.csdn.net/qq_55213436/article/details/140453023
- https://www.sxxdckj.com/cms/a/xi-an-rui-you-xin-xi-ji-shu-zi-xun-you-xian-gong-si-rui-you-tian-yi-ying-yong-xu-ni-hua-xi-tong-cun-zai-SQL-zhu-ru-lou-dong.html
- https://x1lys.github.io/2024/07/31/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BCRCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://www.yijinglab.com/specialized/20230425155642
- https://www.ctfiot.com/109312.html
- https://cn-sec.com/archives/2303547.html
- https://web.scut.edu.cn/2024/0626/c26042a557668/page.htm
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-AgentBoard.XGI-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 瑞友天翼应用虚拟化系统 /RAPAgent.XGI GETApplication SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F3CNE0jfOSB4mPfnz25ljV0dldTK7v4DZuI5hafxb__EYw_u0GgkH6gpgizcH_ragSbjsL1DbRPY_NWi2rmfG0jt9yzv3PuUo5UmD--fB2vlRGPcaDCFebIimk20QbXUdemZuRskYarE2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：瑞友天翼应用虚拟化系统
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

瑞友天翼应用虚拟化系统（GWT System）是一款国内具有自主知识产权的应用虚拟化平台，基于服务器计算（Server-based Computing）。该系统将用户所有应用软件集中部署在天翼服务器上，客户端通过WEB即可快速安全地访问授权的应用软件，实现集中应用、远程接入和协同办公。系统通过独特的RAP协议（Remote Application Protocol）实现高效的远程访问，带宽需求仅为3KB/s（20kbps）。然而，GWT客户端登录参数Computer存在延时注入漏洞，攻击者可利用该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限情况下向服务器写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F/%E7%91%9E%E5%8F%8B%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-RAPAgent%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://0xf4n9x.github.io/realor-tianyi-multiple-sqli2rce.html
- https://drun1baby.top/2024/06/07/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-V7-0-5-1-%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/adminlove520/pocWiki/blob/main/%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9Fsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/629454176
- https://zone.huoxian.cn/d/2738
- https://www.cnblogs.com/hetianlab/p/18281128
- https://rivers.chaitin.cn/blog/cq94tvp0lnechd2449ug
- https://www.aqtd.com/nd.jsp?id=4973
- https://blog.csdn.net/qq_55213436/article/details/140453023
- https://www.sxxdckj.com/cms/a/xi-an-rui-you-xin-xi-ji-shu-zi-xun-you-xian-gong-si-rui-you-tian-yi-ying-yong-xu-ni-hua-xi-tong-cun-zai-SQL-zhu-ru-lou-dong.html
- https://x1lys.github.io/2024/07/31/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BCRCE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://www.yijinglab.com/specialized/20230425155642
- https://www.ctfiot.com/109312.html
- https://cn-sec.com/archives/2303547.html
- https://web.scut.edu.cn/2024/0626/c26042a557668/page.htm
- https://www.h3c.com/cn/d_202305/1844486_30003_0.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%91%9E%E5%8F%8B%E5%A4%A9%E7%BF%BC%E5%BA%94%E7%94%A8%E8%99%9A%E6%8B%9F%E5%8C%96%E7%B3%BB%E7%BB%9F-AgentBoard.XGI-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
